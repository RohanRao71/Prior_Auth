# System Architecture

This document describes how the Prior Authorization Assistant is built: first the high-level structure, then each component in detail (algorithms, data schemas, prompts and file contracts). For the business context and methodology, see [Overview.md](Overview.md).

---

## Part 1: High-level architecture

### 1.1 Architectural style

The system is a **two-phase batch + interactive pipeline** with a **file-based data layer**:

- **Phase A, ingestion (offline, deterministic).** PDFs are converted into JSON and text artifacts under `workflow/<Payer>/`. The only LLM-based step is the Reducto extraction of the UHC master table.
- **Phase B, inference (online, LLM-driven).** A query is routed by table lookups to one policy, then a **chain of single-purpose LLM agents** navigates, verifies, extracts and evaluates.

The phases share no state except the files in `workflow/`. Ingestion can be rerun for one payer without touching inference code, and inference never parses PDFs.

### 1.2 Component diagram

```mermaid
flowchart LR
    subgraph Inputs
        MT[Payer master<br/>CPT table PDF]
        PD[Policy PDFs]
        DL[UHC medical-record<br/>requirements PDF]
    end

    subgraph Ingestion["Phase A: Ingestion - document_ingestion.py"]
        OP[Outline parser<br/>outline_approach/process_Cigna, process_UHC]
        TE["Table extractor<br/>table_scripts/table_extraction (Camelot)<br/>table_scripts/UHC/extract_table (Reducto)"]
        TB[Table builders<br/>create_master_table, process_table,<br/>process_cpts, extract_cpts, UHC/create_table]
    end

    subgraph Store["workflow/Payer/ (file store)"]
        TREE[output/*.txt<br/>section trees]
        JS[jsons/*.json<br/>blocks + sections]
        MTJ[Master_table.json]
        CM[CPT_map.json]
        DOC[doc_list/<br/>procedure_directory + json]
    end

    subgraph Inference["Phase B: Inference"]
        CLI[main_workflow.py / test.py]
        FP["find_policy.py<br/>router"]
        AG[test_inference.py<br/>agent chain]
        LLM[("OpenAI / Groq")]
    end

    OUT["output/*.md, token_usage/usage.json,<br/>tests/jsons/output_latest.json"]

    PD --> OP --> TREE & JS
    MT --> TE
    PD --> TE
    DL --> TE
    TE --> TB --> MTJ & CM & DOC
    TB -- "adds CPT_codes" --> JS

    CLI --> FP
    FP -- reads --> CM & MTJ & TREE & JS & DOC
    FP --> AG <--> LLM
    AG --> OUT
```

### 1.3 Inference sequence

```mermaid
sequenceDiagram
    participant U as User / test.py
    participant R as find_policy (router)
    participant A1 as Agent 1 Navigator
    participant A4 as Agent 4 Verifier
    participant A2 as Agent 2 Extractor
    participant A3 as Agent 3 Evaluator

    U->>R: {Payer, CPT, Condition, [patient_data, patient_documentation]}
    R->>R: CPT_map[CPT] → policy, procedure
    R->>R: Master_table[CPT] → PA status (else "Unsure")
    R->>R: load policy tree + blocks/sections, doc list
    opt documents_list exists (UHC)
        R->>A1: doc-list tree + procedure + condition
        A1-->>R: service ID → its Requirements text added to context
    end
    R->>A1: policy tree + procedure + condition
    A1-->>R: section IDs
    R->>R: gather child_blocks text for those IDs
    R->>A4: gathered text + patient data
    A4-->>R: {"complete": YES/NO, "agent_suggestion"}
    alt incomplete
        R->>A1: tree + procedure + condition + suggestion
        A1-->>R: revised section IDs → regather text
    end
    R->>A2: context + procedure + condition + policy + section titles
    A2-->>R: criteria JSON
    opt EVALUATE_CRITERIA
        R->>A3: patient data + criteria JSON + patient documents
        A3-->>R: criteria JSON + results + missing info + final_result
    end
    R-->>U: {"policy", "output_message"}
```

### 1.4 Key design decisions

| Decision | Rationale |
|---|---|
| **Use the PDF bookmark outline as the document structure** | Payer PDFs ship with clean, hierarchical outlines. This is exact, needs no ML, and produces a tree small enough to put in a prompt. |
| **Route by table lookup, not by LLM** | CPT → policy → PA status is factual data, so lookups make it deterministic and hallucination-free. |
| **LLM navigates a table of contents instead of vector search** | Keeps whole sections and pathways together, prevents mixing criteria across pathways, and makes citations section-level. |
| **One narrow task per agent with fixed output formats** | Each output is easy to parse, log and evaluate. Errors can be traced to a single stage. |
| **A verifier loop (Agent 4)** | Policies cross-reference ("see General Guidelines"). One bounded retry catches these without an open-ended agent loop. |
| **File-based store** | Simple, inspectable and versionable, which suits the current scale (tens of documents). |

---

## Part 2: Low-level design

### 2.1 Directory contracts

```
input_docs/<Payer>/
    master_table/          *.pdf   → master PA code list (Cigna: Camelot, UHC: Reducto)
    policy_docs/           *.pdf   → clinical policies (outline parsing + CPT tables)
    documentation_list/    *.pdf   → UHC only: medical-record requirements

workflow/<Payer>/                    (all generated)
    output/<policy>.txt              section tree shown to Agent 1
    jsons/<policy>.json              blocks, sections, CPT_codes
    Master_table.json                CPT → PA info
    CPT_map.json                     CPT → procedure + programs (policy names)
    table_files/
        extracted_master_table/extracted_table.json   raw master-table extraction
        output_jsons/<policy>.json                     raw Camelot tables per PDF
    doc_list/                        UHC only
        procedure_directory/<doc>.txt                  service tree "S1 | Bariatric Surgery"
        json/<doc>.json                                [{id, Service, Requirements}]

output/           output.md (final answers), intermediate_output.md, context_blocks.txt
token_usage/      usage.json
```

Every path is built from `BASE_DIR = Path(__file__).resolve().parents[n]`, the repository root, so the code doesn't depend on the working directory or the machine. Each writer creates its target folder with `os.makedirs(..., exist_ok=True)`.

### 2.2 Ingestion orchestrator: `document_ingestion.py`

Ensures `input_docs/<Payer>/{policy_docs,master_table,documentation_list}` exist, then for each payer directory:

| Order | Cigna | UHC |
|---|---|---|
| 1 | `table_extraction.main(master, is_master_table=True)` → `create_master_table.main` | `table_scripts/UHC/extract_table.main` (Reducto) → `process_table.main` |
| 2 | per policy: `outline_approach.process_input.main` → `process_Cigna.main` | per doc-list PDF: `table_extraction.main` → `UHC/create_table.main` (**deletes** `table_files/output_jsons/*` afterwards so doc-list tables don't mix with policy tables) |
| 3 | per policy: `table_extraction.main(policy, is_master_table=False)` | per policy: `process_UHC.main` + `table_extraction.main` |
| 4 | `process_cpts.main` → `clean_cpt_jsons` + `code_mapping` | `extract_cpts.main` |

### 2.3 Outline parser: Cigna (`outline_approach/process_Cigna.py`)

**Input:** a policy PDF. **Output:** `output/<doc>.txt` and `jsons/<doc>.json`.

1. **Blocks:** for every page, `page.get_text("blocks")` gives PyMuPDF's native text blocks. Each becomes `{id: "b<n>", page, content, bbox}` with globally sequential IDs.
2. **Sections:** `doc.get_toc()` gives `[level, title, page]`. Each becomes `{id: "S<n>", title, level, page, visible: level <= 2}`. Visible sections are written to the tree file as `"  " * level + "S<n> | <title> -> page <p>"`.
3. **Block assignment (page-boundary sweep):** the sorted start pages of the visible sections define page ranges. A two-pointer sweep assigns every block whose page lies in `[start_i, start_{i+1})` to section *i*. The last visible section takes all remaining blocks.
   - Granularity is **one page**. This works for Cigna because each top-level `CMM-xxx.n` section starts on a new page.
   - Hidden (level > 2) sections get empty `child_blocks`. Their text belongs to their visible ancestor.

**Output JSON:**
```json
{
  "document": {"filename": "ACDF"},
  "blocks":   [{"id": "b17", "page": 3, "content": "...", "bbox": [x0, y0, x1, y1]}],
  "sections": [{"id": "S2", "title": "CMM-601.1: General Guidelines", "level": 2, "page": 3,
                "visible": true, "child_blocks": ["b17", "b18", "..."]}],
  "CPT_codes": [["22551", "Arthrodesis, anterior interbody ..."]]          // added by clean_cpt_jsons
}
```

### 2.4 Outline parser: UHC (`outline_approach/process_UHC.py`)

UHC sections begin **mid-page**, so page granularity is not enough. The parser works at **line level** using bookmark destination coordinates.

1. **`extract_bookmarks`:** `doc.get_toc(simple=False)` includes each bookmark's destination `{page, to: Point(x, y)}`. Each section records `page_index`, `y`, `level`, `outline_index`, `collapsed`, `visible = level <= 2`.
2. **`extract_text_blocks`:** `page.get_text("dict", sort=True)` keeps each native block's **lines with their bboxes**. Image blocks are skipped.
3. **`split_blocks_with_forward_section_state`:** a single forward pass over all lines, holding a *current section* pointer:
   - For each line, advance the pointer past every bookmark whose `(page_index, y)` is at or before the line's `(page, y0)`.
   - If the current section changes inside a native block, the block is **split** into sub-blocks (`make_sub_block`). Sub-blocks get IDs `<parent>_<k>`, bboxes recomputed from their lines, and a `section_id`.
   - The current section **persists across page breaks**, so continuation text stays with its section until the next bookmark is actually reached.
   - Blocks are then renumbered globally to `b1..bn`.
4. **`assign_blocks_to_sections`:** rebuilds each section's `child_blocks` from the blocks' `section_id`. Text before the first bookmark has no section.
5. **`build_structure_tree`:** a stack-based pass over levels sets `parent_id` and `children`.
6. **`write_structure_txt`:** a depth-first indented tree of **all** levels: `S11 | Roux-en-Y Bypass/Gastric Bypass -> page 6`.
7. **`write_json`:** sections `{id, title, level, page, visible, collapsed, y_coord, child_blocks, parent_id, children}` and blocks `{id, page, content, bbox}`.
8. **`print_section_summary`:** a console diagnostic showing each section's block count and previews, used for verification.

### 2.5 Table extraction and lookup tables

**`table_scripts/table_extraction.py`:** `camelot.read_pdf(pages="all", flavor="lattice")`. Each table is stored as `{page, data: [{"0": cell, "1": cell, ...}, ...]}`. Master tables go to `table_files/extracted_master_table/extracted_table.json`, and everything else to `table_files/output_jsons/<doc>.json`.

**Cigna**

- `create_master_table`: fixed column order `program, category, cpt, procedure, pa_requirement, platform, external_notation`. It cleans whitespace, `®` and newlines, skips repeated header rows, and keys the result by CPT → `Master_table.json`.
- `clean_cpt_jsons`: from each policy's tables, keeps two-column tables whose header is `CPT Code | Description` or `HCPCS Code | Description`. Writes `CPT_codes` into the policy JSON.
- `code_mapping`: builds `CPT_map.json` from the master table (`{cpt, procedure, programs: [<master program>]}`, spaces → `_`), then appends each policy document's name to `programs` for every code in its `CPT_codes` (stripping the add-on prefix `+`).
  - Result: `programs[0]` is the master-list program (e.g. `Spine_Surgery`) and `programs[1:]` are the policy documents.

**UHC**

- `extract_table` (Reducto): uploads the master PDF and runs schema-guided extraction. It merges continuation rows ("(cont.)") so each procedure appears once with all its CPT codes and its full third-column text.
- `process_table`: maps each code to `{cpt, procedure, pa_requirement: additional_information + "\n" + third_column_text}` → `Master_table.json`.
- `UHC/create_table`: turns the two-column documentation-requirements table into `[{id: "S<n>", Service, Requirements}]`. Rows with an empty first cell are continuations and are appended to the previous service.
- `policy_docs/extract_cpts`: same table filter as Cigna. `CPT_map.json[cpt] = {cpt, procedure, programs: [<doc>]}`. If a code appears in several policies, the last one processed wins.

### 2.6 Router: `find_policy.py`

```
main(input_details)
  normalize_input_details()      # accepts payer/cpt/condition → Payer/CPT/Condition
  load Master_table.json         (optional; None if missing)
  load CPT_map.json              (required)
  documents_list ← load_documents_list(payer) if not supplied
  if CPT not in CPT_map → print hint, return None
  procedure ← CPT_map[CPT].procedure
  policies  ← CPT_map[CPT].programs[1:] if len > 1 else programs   # skip master-list program name
  policy    ← policies[0]                                          # first policy document only
  load workflow/<Payer>/output/<policy>.txt and jsons/<policy>.json
  cpt_data ← Master_table[CPT]  or  {program: policy, cpt, procedure, pa_requirement: "Unsure"}
  return {"policy": policy, "output_message": answer_question(...)["output_message"]}
```

`load_documents_list(payer)` returns `{exists: True, tree, data}` when `workflow/<Payer>/doc_list/{procedure_directory,json}` both exist, otherwise `{exists: False}`.

**Input contract:**

| Key | Required | Description |
|---|---|---|
| `Payer` | yes | `"Cigna"` or `"UHC"` |
| `CPT` | yes | CPT/HCPCS code as a string |
| `Condition` | yes | Free-text diagnosis or indication |
| `patient_data` | no | Patient JSON (`tests/patient_schema.txt`). Defaults to `{cpt, procedure, condition}`. |
| `patient_documentation` | no | Free text of the patient's clinical documents |
| `documents_list` | no | Loaded automatically if missing |

### 2.7 Agent chain: `test_inference.py`

All agents are LangChain `create_agent(model=llm, system_prompt=...)` with no tools. `llm_provider` selects `ChatOpenAI` (default) or `ChatGroq`, with the model name taken from `.env`. Each call is `agent.invoke({"messages": [{"role": "user", "content": ...}]})`, and the reply is `messages[1].content`.

| Agent | System prompt role | User input | Output contract |
|---|---|---|---|
| **Agent 1: Navigator** (`prompt_1`) | Medical-policy expert locating sections | structure tree, procedure, condition, optional *suggestion* | Newline-separated section IDs (`S4\nS5`). Must include any suggested sections. |
| **Agent 4: Verifier** (`prompt_4`) | Decides whether retrieved guidelines point elsewhere | gathered context, patient data | `{"complete": "YES/NO", "agent_suggestion": "..."}` |
| **Agent 2: Extractor** (`prompt_2`) | PA expert extracting criteria from context only | context, procedure, condition, policy, visited section titles | Criteria JSON (below) |
| **Agent 3: Evaluator** (`prompt_3`) | Provider checking the patient against criteria; told to lean toward passing unclear cases | patient data, criteria JSON, patient documentation | Criteria JSON plus `result` per criterion, `missing info`, `final_result` |

**`answer_question` control flow:**

1. If `documents_list.exists`: Agent 1 picks a service ID from the documentation tree, and that service's `Requirements` text starts `context_str`.
2. Agent 1 is run on the policy tree to get `section_ids`.
3. `get_sections` concatenates `str(cpt_data)` and the `content` of every block in each selected section's `child_blocks`.
   - Only each section's **own** blocks are included, not its descendants'. For UHC the navigator is told to list sub-section IDs explicitly.
4. Agent 4 judges completeness. If `NO`, Agent 1 runs once more with `agent_suggestion` and the context is rebuilt from the new IDs. This is **at most one retry**.
5. Agent 2 extracts the criteria JSON.
6. If `EVALUATE_CRITERIA`, Agent 3 evaluates the patient.
7. Side effects: `output/context_blocks.txt` (overwritten), `output/intermediate_output.md` (appended), `token_usage/usage.json` (list of `{query, call_details: [{call_no, details: usage_metadata}], query_token_usage}`).
8. Any exception becomes `{"error_message": "Failed due to error - ..."}` as the output message.

**Criteria JSON schema** (Agent 2 output, extended by Agent 3):
```json
{
  "Query": {"Condition": "", "CPT": "", "Procedure_name": ""},
  "Payer": "Cigna",
  "Prior auth required": "Yes | No | AddOn | Unsure",
  "Policy Name": "",
  "Referred Sections": [],
  "Medical Necessity Criteria": [{
      "Criterion ID": 1, "Criterion": "", "Condition/Indication": "",
      "Logic": "AND | OR | null", "Threshold": "> 6 weeks | null",
      "Exception/Exclusion": "", "Document required": "", "Source text": "",
      "result": {"MET": "YES | NO", "Reason": "", "supporting_patient_evidence": []}   // Agent 3
  }],
  "Non-Indications": [],
  "Important criteria & exceptions": [],
  "missing info": [],                                                                  // Agent 3
  "final_result": "MET | NOT MET | UNKNOWN | CONFLICT/REVIEW | NOT APPLICABLE"          // Agent 3
}
```

**Typical LLM cost per query:** 4 calls (doc-list, navigate, verify, extract), plus 1 if the verifier asks for a retry and 1 if evaluation is on.

### 2.8 Entry points

| Script | Status | Purpose |
|---|---|---|
| `document_ingestion.py` | current | Phase A orchestrator |
| `main_workflow.py` | current | Interactive loop. Validates the payer, attaches `documents_list`, calls `find_policy.main`, appends to `output/output.md`. |
| `test.py` | current | Batch evaluation. Extracts the text of `tests/synthetic_docs/C<n>_*.pdf` with PyMuPDF and groups it by case ID (→ `tests/documentation_lookup.json`). Runs every case in `tests/jsons/test_cases.json` and appends parsed outputs with `case_id` to `tests/jsons/output_latest.json`. **Requires `EVALUATE_CRITERIA = True`** to get verdicts. |
| `main.py` | legacy | Earlier loop. Its UHC branch uses the RAG path (`pipeline/UHC/llm_reranking` + `UHC/answer.py`) and legacy file locations. |
| `testing.py`, `process_input.py`, `print_tree.py` | legacy | Docling-era single-policy Q&A, pipeline runner, tree printer |

### 2.9 Evaluation tooling (`tests/`)

- `store_results.py`: reads `tests/jsons/output.json`, joins it to the test cases by `case_id`, and writes `csv_results/run<N>/case_level_results.csv` (expected vs. system verdict) and `criterion_level_results.csv` (per-criterion MET/NOT MET, evidence and reason). `RUN_NO` and the output slice (`results[184:]`) are set by hand for each run.
- `calculate_metrics.py`: maps the 5 labels to integers and writes a scikit-learn `classification_report` and a seaborn confusion-matrix heatmap per run. Criterion-level scoring follows the `continue` statement and is currently skipped.
- `make_table.py`: generates `Synthetic_Test_Cases.csv` and the criterion-level table from `test_cases.json` and `Policy_Ground_Truth.csv`.

### 2.10 Legacy subsystem: Docling pipeline and hybrid RAG (`pipeline/`)

Kept for reference and comparison. It isn't called by the current workflow (`docling_approach = False`).

- **Docling parsing** (`pipeline/blocks.py → sections.py → mapping.py → add_path.py → units.py → child_sections.py → merge.py`): Docling JSON → typed blocks (`section_header` with level, text) → sections with breadcrumb `path`, `child_blocks`, `child_sections` → `merged_<doc>.json`, with trees produced by `print_tree.py`. The trees are truncated to level ≤ 3 or ≤ 2 when a document has more than 150 or 500 sections.
- **Chunking** (`pipeline/UHC/chunk.py`): per section, sentence split with a 3,000-character max and 300-character overlap. Each chunk is prefixed with the section path and title.
- **Embedding** (`embed.py`): OpenAI-compatible embeddings endpoint (Ollama or llama.cpp) with the prompt `title: <doc> | text: <chunk>`.
- **Storage** (`vector_db_utils/insert.py`): ChromaDB persistent collection `UHC_docs` with metadata `{chunk_id, source, version, parent_section_id, path}`.
- **Retrieval** (`llm_reranking.py`): BM25 top 20 plus vector top 20, each reranked by the cross-encoder `ms-marco-MiniLM-L-6-v2`, merged by score, deduplicated, top K = 5 → context for `UHC/answer.py`.

### 2.11 Configuration

| Setting | Location | Default |
|---|---|---|
| LLM provider | `llm_provider` in `test_inference.py` | `"openai"` |
| Patient evaluation | `EVALUATE_CRITERIA` in `test_inference.py` | `False` |
| Docling vs outline data | `docling_approach` in `find_policy.py` / `test_inference.py` | `False` |
| Visible tree depth | `visible = level <= 2` in both outline parsers | 2 |
| Keys and model names | `.env` (see `.env.example`, plus `REDUCTO_API_KEY`) | — |

### 2.12 Known technical limitations

| Area | Limitation | Effect |
|---|---|---|
| Output parsing | Agent 4 and `test.py` use `json.loads` on raw model text | A reply wrapped in markdown fences raises an error, and the query returns an `error_message`. |
| Policy choice | Only the first policy in `programs[1:]` is used | Codes governed by several policies are only answered from one. |
| Cigna text assignment | Page granularity, and only level ≤ 2 sections hold text | A section starting mid-page picks up neighboring text, and level-3 subsections can't be targeted on their own. |
| Section expansion | `get_sections` doesn't include descendant blocks | If the navigator lists only a parent section, the sub-section text is missing from the context. |
| UHC CPT map | Last-writer-wins per code | A code shared by policies maps to only one of them. |
| Code-mapping edge case | Multi-code cells in the Cigna master table map to a bare list rather than a `{cpt, procedure, programs}` record | Those codes can fail at routing until a policy CPT table overwrites them. |
| Storage | Flat JSON files, everything loaded into memory per query | Fine for tens of policies. Would need an index or database at payer scale. |
| Retry depth | Verifier loop runs at most once | Cross-references more than one hop deep aren't followed. |
