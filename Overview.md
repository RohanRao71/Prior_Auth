# Project Overview

This document explains **why** the system exists, **what** it does, and **how** it was built and evaluated. For the component-level design, see [Architecture.md](Architecture.md).

---

## 1. Background: what prior authorization is

In US healthcare, many procedures, imaging studies and drugs need **prior authorization (PA)**: the insurer (the *payer*) has to approve the service *before* it is performed, or it will not pay. To get approval, the provider's office submits a request showing that the service is **medically necessary** for this patient according to the payer's published **medical policy** (also called a *coverage policy* or *clinical guideline*).

Medical policies are long PDF documents, often 30–60 pages each. A single policy typically contains:

- **Coverage rules and medical necessity criteria**, organized by procedure and indication and joined by nested AND/OR logic ("ALL of the following… ANY of the following…").
- **Thresholds**, e.g. "failure of ≥ 6 weeks of conservative therapy", "removal of at least one-half of the vertebral body", "BMI ≥ 40".
- **Exceptions and non-indications**, i.e. situations where the service is *not* covered.
- **Documentation requirements**: which clinical records must accompany the request.
- **Code tables** listing the CPT/HCPCS billing codes the policy governs.

Separately, each payer publishes **master code lists** stating which CPT codes need PA at all, and some payers (UHC) publish a separate **medical-record requirements** document listing what to submit per service.

## 2. Problem statement

For every PA request, a provider's staff must:

1. Work out whether the CPT code needs PA with this payer, by searching the master code list.
2. Find the right policy document for that code.
3. Find the section(s) that apply to the patient's specific condition, out of dozens of sections and sub-pathways.
4. Pull out every criterion, with its logic, thresholds and exceptions.
5. Work out which documents are needed to prove each criterion.
6. Check the patient's chart against each criterion before submitting.

This is **slow, repetitive and error-prone**. A missed criterion or missing document leads to a **denial**, which delays care, causes resubmissions and appeals, and costs the provider money. The work also needs staff who can read dense clinical policy language.

**Goal:** given a **payer**, a **CPT code** and a **patient condition** (and optionally the patient's clinical documents), automatically produce:

- whether PA is required,
- the complete, structured list of applicable medical necessity criteria, each with its logic, threshold, exceptions, required documentation and a citation back to the policy text, and
- an assessment of whether the patient meets those criteria, with evidence and a list of missing information.

### Why this is hard for a straightforward LLM / RAG approach

- **Documents are long and highly structured.** Criteria are nested under procedure → indication → pathway headings, and the same criterion wording ("6 weeks of conservative therapy") appears in many sections with different meanings. Similarity-based chunk retrieval tends to return text from the *wrong* pathway.
- **Precision matters more than recall of loosely related text.** Mixing criteria from two pathways yields a wrong answer, not just a noisy one.
- **Criteria reference each other** ("see General Guidelines", "in addition to the criteria in section X").
- **Codes link to policies through tables**, not prose, so the mapping has to be extracted structurally.

## 3. Proposed system

A **document-structure-aware LLM pipeline** that navigates a policy the way a human expert does, using its table of contents:

1. **Offline ingestion.** Each policy PDF is turned into:
   - a compact **section tree** (from the PDF's bookmark outline) that an LLM can read in a few hundred tokens, and
   - a **block store** mapping each section ID to its text blocks.
   Payer code tables are extracted into a **CPT → policy map** and a **CPT → PA-requirement table**.
2. **Deterministic routing.** The CPT code selects the policy document and its PA status through table lookups. No LLM is involved, so this step cannot hallucinate.
3. **Agentic navigation.** An LLM reads only the section tree and picks the section IDs relevant to the procedure and condition. A verifier agent checks whether those sections refer elsewhere; if so, navigation repeats with a hint.
4. **Grounded extraction.** Only the text of the selected sections is sent to an extraction agent, which returns criteria as **structured JSON** with source citations.
5. **Patient evaluation (optional).** An evaluation agent marks each criterion MET or not, citing evidence from the patient's record, lists missing information, and gives an overall verdict.

This approach is called *vectorless* or *tree-navigation* retrieval. It replaces embedding similarity with the document's own structure, which keeps context small, keeps whole pathways together, and makes every answer traceable to named sections.

## 4. Methodology

The project was developed iteratively, and earlier approaches are still in the repository:

| Iteration | Approach | Outcome |
|---|---|---|
| 1 | **Docling** layout parsing → section headers and text blocks → parent/child section tree (`pipeline/`) | Good structure, but header detection was noisy on some PDFs and trees were very large (hundreds of sections), so they had to be truncated by depth. |
| 2 | **Hybrid RAG** for UHC: sentence-aware chunking (3,000 characters, 300 overlap) → embeddings in ChromaDB + BM25 → cross-encoder reranking (`pipeline/UHC/`) | Retrieved relevant text, but chunks from different pathways were mixed together, and citations were chunk-level rather than section-level. |
| 3 | **PDF bookmark outline** (PyMuPDF `get_toc`) as the authoritative section tree, with text blocks assigned to sections (`outline_approach/`) — **current** | Payer PDFs have clean bookmark outlines, so the trees are exact, compact and cheap to build. This is the approach the production workflow uses. |

Other methodological choices:

- **Payer-specific parsing.** Cigna and UHC PDFs differ in layout. Cigna sections start on new pages, so page-boundary assignment is enough. UHC sections start mid-page, so a line-level state machine splits text blocks exactly at bookmark positions.
- **Tables are handled separately from prose.** Camelot (lattice mode) extracts ruled tables (Cigna master list, per-policy CPT tables, UHC documentation list). The UHC master table spans 32 pages and continues across them, so it is extracted with the Reducto LLM-based extraction API and a JSON schema.
- **Prompting for structure.** Each agent has one narrow job and a fixed output format (a list of section IDs, a completeness flag, or a criteria JSON schema). This makes outputs machine-parseable and easy to evaluate.
- **Asymmetric-risk instruction.** The evaluation prompt tells the model to lean toward passing unclear cases, because wrongly denying a patient who qualifies is considered worse than letting the payer reject a borderline request.
- **Synthetic, ground-truthed evaluation.** Because real patient data cannot be used, a synthetic test set was built with known expected outcomes, including deliberately hard cases (boundary thresholds, missing documents, conflicting evidence). See §8.

## 5. Tools and technologies

| Category | Tool | Role |
|---|---|---|
| Language | Python 3.12+ | Everything |
| PDF parsing | **PyMuPDF** (`pymupdf`) | Bookmark outline (`get_toc`), text blocks and lines with bounding boxes, reading synthetic patient PDFs |
| Table extraction | **Camelot** (lattice) | Ruled tables: Cigna master CPT list, per-policy CPT tables, UHC documentation requirements |
| Table extraction | **Reducto** API | Schema-guided extraction of the multi-page UHC master table |
| LLM orchestration | **LangChain** (`create_agent`, `ChatOpenAI`, `ChatGroq`) | The agent chain |
| LLM providers | **OpenAI** (default) / **Groq** | Navigation, verification, extraction, evaluation |
| Legacy parsing | **Docling** | Iteration 1 layout parsing |
| Legacy retrieval | **ChromaDB**, **rank-bm25**, **sentence-transformers** cross-encoder (`ms-marco-MiniLM-L-6-v2`), Ollama/OpenAI-compatible embeddings | Iteration 2 hybrid RAG |
| Evaluation | **pandas**, **scikit-learn**, **matplotlib**, **seaborn** | Results tables, classification reports, confusion matrices |
| Config | **python-dotenv** | API keys and model names from `.env` |

## 6. End-to-end workflow

### 6.1 Offline: ingestion (`document_ingestion.py`)

For each payer folder under `input_docs/`:

**Cigna**
1. Master CPT list PDF → Camelot → `Master_table.json` (CPT → program, category, procedure, PA requirement, platform, notes).
2. Each policy PDF → `process_Cigna` → section tree (`.txt`) and blocks/sections JSON.
3. Each policy PDF → Camelot → its CPT code tables.
4. `process_cpts` → attach each policy's CPT list to its JSON and build `CPT_map.json` (CPT → procedure + list of programs/policies).

**UHC**
1. Master table PDF → Reducto → `Master_table.json` (CPT → procedure, PA requirement text).
2. Medical-record-requirements PDF → Camelot → `create_table` → a service tree (`S1 | Bariatric Surgery`, …) plus a JSON of each service's required documents.
3. Each policy PDF → `process_UHC` → section tree and blocks/sections JSON.
4. Each policy PDF → Camelot → `extract_cpts` → `CPT_map.json`.

Everything is written to `workflow/<Payer>/`.

### 6.2 Online: query (`main_workflow.py` → `find_policy.py` → `test_inference.py`)

1. The user enters **payer, CPT, condition**.
2. If the payer has a documentation-requirements list (UHC), it is loaded.
3. **Routing:** `CPT_map.json[cpt]` gives the procedure name and policy name. The policy's tree and block JSON are loaded. `Master_table.json[cpt]` gives the PA status, or `"Unsure"` if the code isn't listed.
4. **Documentation list (UHC):** Agent 1 picks the matching service from the documentation tree, and that service's requirements text starts the context.
5. **Navigation:** Agent 1 reads the policy tree and returns section IDs.
6. **Context assembly:** the CPT record and the text of every block under the selected sections are concatenated.
7. **Completeness check:** Agent 4 decides whether the context is self-contained. If not, its suggestion is fed back to Agent 1, which navigates again.
8. **Extraction:** Agent 2 produces the criteria JSON.
9. **Evaluation (if enabled):** Agent 3 adds a per-criterion `result`, `missing info` and an overall `final_result`.
10. Output is appended to `output/output.md`, and token usage is logged.

## 7. How data moves through the system

```
                      ┌──────────── OFFLINE (once per document) ────────────┐
 Payer master PDF ──► Camelot/Reducto ──► Master_table.json  (CPT → PA status)
 Policy PDF ───────► Camelot ──────────► CPT tables ──► CPT_map.json (CPT → policy)
 Policy PDF ───────► PyMuPDF outline ──► <policy>.txt     (section tree, IDs S1..Sn)
                  └► PyMuPDF text ─────► <policy>.json    (blocks b1..bn + sections→blocks)
 UHC doc-req PDF ──► Camelot ──────────► doc_list tree + doc_list json
                      └──────────────────────────────────────────────────────┘

                      ┌──────────────── ONLINE (per query) ─────────────────┐
 (payer, CPT, condition [, patient record, patient docs])
   │
   ├─► CPT_map.json ─────► policy name, procedure name
   ├─► Master_table.json ► PA required? (or "Unsure")
   ├─► <policy>.txt ─────► Agent 1 (navigator) ─► section IDs
   │                                                  │
   │         <policy>.json: section → child_blocks ◄──┘
   │                          → context text (+ UHC doc-req text)
   │                                     │
   │                      Agent 4 (verifier) ── incomplete? ─► Agent 1 again with hint
   │                                     │ complete
   │                      Agent 2 (extractor) ─► criteria JSON
   │                                     │
   └─► patient data/docs ─► Agent 3 (evaluator) ─► criteria JSON + per-criterion results
                                                   + missing info + final_result
                      └──────────────────────────────────────────────────────┘
```

**Data types and why each is used**

| Data | Source | Why it is needed |
|---|---|---|
| Payer master CPT table | Payer PDF | Authoritative answer to "is PA required for this code?", and maps codes to programs |
| Per-policy CPT tables | Inside each policy PDF | Links a code to the exact policy document that governs it |
| Policy bookmark outline | PDF metadata | A compact, accurate table of contents for the navigator agent |
| Policy text blocks | PDF body | The actual criteria text sent to the extractor, cited in output |
| UHC medical-record requirements | Separate UHC PDF | Service-level list of documents to submit, which UHC policies don't spell out |
| Patient record (JSON) | Synthetic (schema in `tests/patient_schema.txt`) | Structured demographics, diagnosis, symptoms with durations, treatments, imaging, labs, assessments |
| Patient documents (PDF) | Synthetic (`tests/synthetic_docs/`) | Realistic free-text evidence (physician notes, MRI and X-ray reports, PT notes, cotinine tests) |

**Example output (abridged, real system output)**

```json
{
  "Query": {"Condition": "Adjacent segment disease at C5-C6 with right upper extremity radiculopathy, prior C6-C7 fusion",
            "CPT": "63075", "Procedure_name": "Discectomy, anterior, ... cervical, single interspace"},
  "Payer": "Cigna",
  "Prior auth required": "Unsure",
  "Policy Name": "ACDF",
  "Referred Sections": ["CMM-601.7: Adjacent Segment Disease", "CMM-601.3: Anterior Cervical Discectomy"],
  "Medical Necessity Criteria": [{
      "Criterion ID": 1,
      "Criterion": "The anterior cervical discectomy must be performed with a cervical fusion.",
      "Logic": "AND", "Threshold": null, "Exception/Exclusion": null,
      "Document required": "Operative plan confirming fusion will be performed with the discectomy.",
      "Source text": "CMM-601.3: “Anterior cervical discectomy must be performed with a cervical fusion.”",
      "result": {"MET": "NO", "Reason": "Signed operative plan not uploaded.", "supporting_patient_evidence": ["..."]}
  }],
  "Non-Indications": [],
  "Important criteria & exceptions": ["At least two conservative treatment categories are required unless contraindicated.", "..."],
  "missing info": ["Signed operative plan or surgical consent confirming ... fusion."],
  "final_result": "UNKNOWN"
}
```

## 8. Verification and validation

### 8.1 Verification (is the system built correctly?)

Each stage writes its intermediate output to disk so it can be inspected:

| Stage | Artifact | What is checked |
|---|---|---|
| Outline parsing | `workflow/<Payer>/output/*.txt`, plus the console section summary from `process_UHC` | The tree matches the PDF's bookmarks. Every section has blocks, and block previews belong to the right heading. |
| Table extraction | `Master_table.json`, `CPT_map.json`, `table_files/` | CPT codes map to the correct policy and procedure description. |
| Navigation | `output/intermediate_output.md` (query, selected section IDs, extractor output) | The navigator picked the correct pathway. |
| Context | `output/context_blocks.txt` | Exactly the right policy text reached the extractor. |
| Cost | `token_usage/usage.json` | Tokens per LLM call and per query. |

The extraction prompts also enforce grounding: "use only the supplied context", plus a mandatory **Source text** citation per criterion, so each criterion can be checked against the PDF by hand.

### 8.2 Validation (does it solve the problem?)

**Test set (`tests/`)**: built for the Cigna cervical-spine policy (ACDF, CMM-601):

| Asset | Contents |
|---|---|
| `Policy_Ground_Truth.csv` | 114 hand-written criteria for 5 CPT codes (22220, 22551, 22554, 63075, 63081): logic, thresholds, documentation, exceptions, page, section and source text |
| `jsons/test_cases.json` | **62 synthetic patient cases** (10–14 per CPT) in the patient JSON schema, each with an expected overall result |
| `case_level_ground_truth.csv` | Expected verdict, missing info and exception per case |
| `criterion_level_ground_truth.csv` | About 1,500 rows: per case, per criterion |
| `doc_tracker.csv` + `synthetic_docs/` | About 360 synthetic clinical PDFs, with the criteria each document provides evidence for |

The case types deliberately cover hard situations: *All Criteria Met* (including alternative pathways such as radiculopathy and myelopathy), *One Criterion Not Met*, *Information Missing*, *Missing Document*, *Wrong Condition / Non-indication*, *Exception*, *Conflicting Evidence*, and **boundary conditions** (exactly at, just below and just above a threshold, e.g. exactly 6 weeks).

**Procedure:** `test.py` runs every case through the full pipeline with evaluation turned on, passing in the structured patient record and the concatenated text of that case's synthetic PDFs. `tests/store_results.py` turns the outputs into case-level and criterion-level CSVs, and `tests/calculate_metrics.py` produces a scikit-learn classification report and confusion matrix per run (`tests/csv_results/run1..4/`).

**Results (case-level verdict over 5 classes):**

| Run | Cases | Accuracy | Macro F1 | MET recall | NOT MET recall | UNKNOWN precision |
|---|---|---|---|---|---|---|
| 1 | 62 | 0.63 | 0.60 | 0.36 | 0.95 | 0.35 |
| 2 | 62 | 0.68 | 0.74 | 0.36 | 1.00 | 0.35 |
| 3 | 60 | 0.70 | 0.76 | 0.37 | 1.00 | 0.39 |
| 4 | 19 | 0.63 | 0.71 | 0.30 | 1.00 | 0.22 |

**Interpretation**

- **Strengths:** when the system says `MET` it is always right (precision 1.00). `NOT MET` is caught almost every time, and `CONFLICT/REVIEW` is detected reliably from run 2 on. The navigator and extractor consistently find the right criteria.
- **Main weakness:** the system is **too conservative**. About two-thirds of qualifying patients are labeled `UNKNOWN`, even though the prompt asks it to lean toward passing unclear cases. Likely causes: strict reading of documentation requirements (for example, an unsigned operative plan treated as missing evidence), and AND-chains where one uncertain criterion drags the whole case down.
- **Not yet measured:** criterion-level accuracy. The ground truth and the CSV export exist, but criterion scoring in `calculate_metrics.py` is currently skipped.

## 9. Scope and future work

- Ingest more payers and policies. Only 7 Cigna and 5 UHC policies are ingested today.
- Extend the validation set to UHC policies and to criterion-level scoring.
- Improve `MET` recall: calibrate the evaluator prompt, separate "evidence missing" from "evidence contradicts", and apply AND/OR logic in code rather than leaving it to the LLM.
- Make LLM JSON output robust with structured-output / JSON mode instead of parsing raw strings.
- Assign Cigna text at line level, as UHC already does, so sections that start mid-page get exact text.
