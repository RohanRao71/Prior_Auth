import pymupdf
import json
from pathlib import Path
import os
BASE_DIR = Path(__file__).resolve().parents[1].as_posix()  # project root


OUTPUT_PATH = f"{BASE_DIR}/workflow"



os.makedirs(OUTPUT_PATH,exist_ok=True)

# EXTRACT PDF OUTLINE / BOOKMARKS

def extract_bookmarks(doc):
    """
    Extract the complete PDF bookmark tree.

    PyMuPDF get_toc(simple=False) returns:

        [
            level,
            title,
            toc_page,
            destination_dict
        ]

    destination_dict contains the actual zero-based page
    and destination point.

    IMPORTANT:
    The destination point is used as the section boundary.
    Text extraction is handled separately at line level so that
    a bookmark can split a native PDF text block.
    """

    toc = doc.get_toc(simple=False)

    sections = []

    for index, item in enumerate(toc):

        if len(item) < 4:
            continue

        level, title, toc_page, dest = item

        if not isinstance(dest, dict):
            continue

        page_index = dest.get("page")

        point = dest.get("to")

        if page_index is None:
            continue

        if point is None:
            x = None
            y = None
        else:
            x = point.x
            y = point.y

        page_number = page_index + 1

        # Keep the original outline collapse state separately.
        # "collapse" describes the PDF outline UI, not whether
        # the section/content exists.
        collapsed = bool(dest.get("collapse", False))

        section_id = f"S{len(sections) + 1}"

        sections.append({
            "id": section_id,
            "title": title.strip(),
            "level": level,
            "page": page_number,
            "page_index": page_index,
            "x": x,
            "y": y,
            "outline_index": index,

            # Kept as a separate field so it is not confused with
            # section/content visibility.
            "collapsed": collapsed,

            # Matches the convention from the original script:
            # level 3+ entries are treated as non-visible in the
            # final structure representation.
            "visible": level <= 2,

            # Filled later
            "child_blocks": []
        })

    return sections



# EXTRACT TEXT AT LINE LEVEL

def extract_text_blocks(doc):
    """
    Extract native PDF text blocks using page.get_text("dict").

    Why "dict" instead of page.get_text("blocks")?

    A single PyMuPDF native block can contain multiple headings
    and paragraphs, for example:

        Vasculitis
        Kawasaki Disease
        There is insufficient quality evidence...
        Mori et al...

    If we use the whole native block as the assignment unit,
    everything gets assigned to the first section.

    Here we preserve native blocks when possible, but retain
    line-level geometry so a bookmark can split a native block.

    Returned records contain:

        id
        page
        content
        bbox
        lines

    "lines" is internal metadata used for section splitting.
    """

    blocks = []
    block_counter = 1

    for page_index, page in enumerate(doc):

        page_number = page_index + 1

        page_dict = page.get_text("dict", sort=True)

        for raw_block in page_dict.get("blocks", []):

            # Ignore image/non-text blocks.
            if raw_block.get("type") != 0:
                continue

            raw_lines = raw_block.get("lines", [])

            line_records = []

            for raw_line in raw_lines:

                spans = raw_line.get("spans", [])

                line_text = "".join(
                    span.get("text", "")
                    for span in spans
                )

                line_text = line_text.rstrip()

                if not line_text.strip():
                    continue

                line_bbox = raw_line.get("bbox")

                if not line_bbox or len(line_bbox) != 4:
                    continue

                line_records.append({
                    "text": line_text,
                    "bbox": [
                        float(line_bbox[0]),
                        float(line_bbox[1]),
                        float(line_bbox[2]),
                        float(line_bbox[3])
                    ]
                })

            if not line_records:
                continue

            # Native block bbox.
            block_bbox = raw_block.get("bbox")

            if not block_bbox or len(block_bbox) != 4:
                xs0 = [line["bbox"][0] for line in line_records]
                ys0 = [line["bbox"][1] for line in line_records]
                xs1 = [line["bbox"][2] for line in line_records]
                ys1 = [line["bbox"][3] for line in line_records]

                block_bbox = [
                    min(xs0),
                    min(ys0),
                    max(xs1),
                    max(ys1)
                ]

            block = {
                "id": f"b{block_counter}",
                "page": page_number,

                # This is replaced/filled after section splitting.
                "content": "\n".join(
                    line["text"] for line in line_records
                ).strip(),

                "bbox": [
                    float(block_bbox[0]),
                    float(block_bbox[1]),
                    float(block_bbox[2]),
                    float(block_bbox[3])
                ],

                # Internal line-level representation.
                "lines": line_records
            }

            blocks.append(block)
            block_counter += 1

    return blocks


# CREATE SECTION-AWARE BLOCKS

def make_sub_block(parent_block, lines, section_id, sub_index):
    """
    Create a block from a subset of the lines belonging to one
    section.

    The original native block is preserved when it does not cross
    a section boundary. If it crosses one or more bookmarks,
    multiple sub-blocks are created.

    Each sub-block gets its own ID.
    """

    if not lines:
        return None

    bbox = [
        min(line["bbox"][0] for line in lines),
        min(line["bbox"][1] for line in lines),
        max(line["bbox"][2] for line in lines),
        max(line["bbox"][3] for line in lines)
    ]

    return {
        "id": f"{parent_block['id']}_{sub_index}",
        "page": parent_block["page"],
        "content": "\n".join(
            line["text"] for line in lines
        ).strip(),
        "bbox": bbox,
        "section_id": section_id
    }


def split_blocks_with_forward_section_state(blocks, sections):
    """
    Assign text to bookmark sections using one forward pass.

    The state machine maintains the current section and advances through
    bookmark boundaries as text lines reach them. Section state persists
    across page breaks.

    This handles both:
      1. A section continuing onto later pages.
      2. Multiple bookmark headings occurring inside one native PDF block.
    """

    if not blocks:
        return []

    # Keep the original section list unchanged for hierarchy/JSON output.
    # This ordered copy is used only for document traversal.
    ordered_sections = sorted(
        sections,
        key=lambda section: (
            section["page_index"],
            section["y"] if section["y"] is not None else 0.0,
            section["x"] if section["x"] is not None else 0.0,
            section.get("outline_index", 0),
        )
    )

    section_index = 0
    current_section = None
    final_blocks = []

    for block in blocks:
        page_index = block["page"] - 1

        groups = []
        current_group_section = None
        current_lines = []

        for line in block["lines"]:
            line_y = line["bbox"][1]

            # Advance the state through every bookmark boundary reached
            # by this line.
            while section_index < len(ordered_sections):
                next_section = ordered_sections[section_index]

                section_page = next_section["page_index"]
                section_y = (
                    next_section["y"]
                    if next_section["y"] is not None
                    else 0.0
                )

                reached = (
                    section_page < page_index
                    or (
                        section_page == page_index
                        and section_y <= line_y
                    )
                )

                if not reached:
                    break

                current_section = next_section
                section_index += 1

            # current_section intentionally persists across page breaks.
            # A continuation block therefore remains in the previous section
            # until the next bookmark boundary is actually reached.
            section_changed = (
                (current_group_section is None and current_section is not None)
                or (
                    current_group_section is not None
                    and current_section is None
                )
                or (
                    current_group_section is not None
                    and current_section is not None
                    and current_group_section["id"] != current_section["id"]
                )
            )

            if section_changed:
                if current_lines:
                    groups.append(
                        (current_group_section, current_lines)
                    )

                current_group_section = current_section
                current_lines = []

            current_lines.append(line)

        if current_lines:
            groups.append(
                (current_group_section, current_lines)
            )

        sub_index = 1

        for section, group_lines in groups:
            section_id = (
                section["id"]
                if section is not None
                else None
            )

            sub_block = make_sub_block(
                block,
                group_lines,
                section_id,
                sub_index,
            )

            if sub_block is not None:
                final_blocks.append(sub_block)
                sub_index += 1

    # Re-number globally after splitting.
    for index, block in enumerate(final_blocks, start=1):
        block["id"] = f"b{index}"

    return final_blocks


def extract_section_aware_blocks(doc, sections):
    """
    Extract native PDF text blocks and assign them to bookmark sections
    with a single forward state-machine pass.

    Native blocks are retained whenever possible. A native block is split
    only when the section changes between its lines.
    """

    native_blocks = extract_text_blocks(doc)

    return split_blocks_with_forward_section_state(
        native_blocks,
        sections,
    )


# ============================================================
# ASSIGN BLOCKS TO SECTIONS
# ============================================================

def assign_blocks_to_sections(blocks, sections):
    """
    Rebuild child_blocks from the section_id values generated by
    the line-aware splitter.

    Blocks before the first bookmark have section_id=None.
    """

    for section in sections:
        section["child_blocks"] = []

    section_lookup = {
        section["id"]: section
        for section in sections
    }

    for block in blocks:

        section_id = block.get("section_id")

        if section_id is None:
            continue

        section = section_lookup.get(section_id)

        if section is not None:
            section["child_blocks"].append(
                block["id"]
            )

    return blocks, sections


# ============================================================
# BUILD STRUCTURE TREE
# ============================================================

def build_structure_tree(sections):
    """
    Build parent/child relationships from bookmark levels.

    Example:

        S1 level 1
          S2 level 2
            S3 level 3
          S4 level 2
    """

    stack = []

    for section in sections:

        level = section["level"]

        while stack and stack[-1]["level"] >= level:
            stack.pop()

        if stack:

            parent = stack[-1]

            section["parent_id"] = parent["id"]

            if "children" not in parent:
                parent["children"] = []

            parent["children"].append(
                section["id"]
            )

        else:

            section["parent_id"] = None

        stack.append(section)

    for section in sections:

        if "children" not in section:
            section["children"] = []

    return sections


# ============================================================
# WRITE STRUCTURE TREE TXT
# ============================================================

def write_structure_txt(sections,output_path):
    """
    Write a human-readable bookmark/section tree.
    """

    section_lookup = {
        section["id"]: section
        for section in sections
    }

    root_sections = [
        section
        for section in sections
        if section["parent_id"] is None
    ]

    with open(
        output_path,
        "w",
        encoding="utf-8"
    ) as f:

        def write_section(section_id, indent):

            section = section_lookup[section_id]

            spaces = " " * indent

            f.write(
                f"{spaces}"
                f"{section['id']} | "
                f"{section['title']} "
                f"-> page {section['page']}"
            )

            f.write("\n")

            for child_id in section["children"]:

                write_section(
                    child_id,
                    indent + 2
                )

        for section in root_sections:

            write_section(
                section["id"],
                2
            )


# ============================================================
# WRITE JSON
# ============================================================

def write_json(
    input_path,
    doc,
    blocks,
    sections,
    output_path
):

    output_sections = []

    for section in sections:

        output_sections.append({
            "id": section["id"],
            "title": section["title"],
            "level": section["level"],
            "page": section["page"],
            "visible": section["visible"],
            "collapsed": section["collapsed"],
            "y_coord": section["y"],
            "child_blocks": section["child_blocks"],
            "parent_id": section["parent_id"],
            "children": section["children"]
        })

    output_blocks = []

    for block in blocks:

        output_block = {
            "id": block["id"],
            "page": block["page"],
            "content": block["content"],
            "bbox": block["bbox"]
        }

        if block.get("section_id") is not None:

            output_block["section_id"] = (
                block["section_id"]
            )

        output_blocks.append(output_block)

    data = {
        "document": {
            "filename": Path(input_path).stem
        },

        "blocks": output_blocks,

        "sections": output_sections
    }

    with open(
        output_path,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            data,
            f,
            indent=4,
            ensure_ascii=False
        )

    # --------------------------------------------------------
    # Diagnostics
    # --------------------------------------------------------

    unassigned = [
        block
        for block in blocks
        if block.get("section_id") is None
    ]

    print()
    print("-" * 80)

    print(
        f"Total output blocks: {len(blocks)}"
    )

    print(
        f"Unassigned blocks: {len(unassigned)}"
    )

    if unassigned:

        print()
        print("First unassigned blocks:")

        for block in unassigned[:10]:

            print(
                f"  {block['id']} "
                f"page={block['page']} "
                f"y={block['bbox'][1]:.2f}"
            )

            print(
                f"      {block['content'][:120]}"
            )


# ============================================================
# VALIDATE SECTION ASSIGNMENTS
# ============================================================

def print_section_summary(sections, blocks):
    """
    Print a useful summary so you can quickly inspect whether
    headings such as "Kawasaki Disease" are being assigned to
    their own bookmark section.
    """

    print()
    print("-" * 80)
    print("SECTION SUMMARY")
    print("-" * 80)

    block_lookup = {
        block["id"]: block
        for block in blocks
    }

    for section in sections:

        child_ids = section["child_blocks"]

        print()
        print(
            f"{section['id']} | "
            f"{section['title']} | "
            f"page={section['page']} | "
            f"blocks={len(child_ids)}"
        )

        # Show the first two assigned blocks as a diagnostic.
        for block_id in child_ids[:2]:

            block = block_lookup[block_id]

            preview = (
                block["content"]
                .replace("\n", " ")
                .strip()
            )

            if len(preview) > 120:
                preview = preview[:120] + "..."

            print(
                f"    {block_id}: {preview}"
            )


# ============================================================
# MAIN
# ============================================================

def main(input_path,payer):

    doc_name = Path(input_path).stem
    doc = pymupdf.open(input_path)
    print()
    print("=" * 80)
    print("PDF OUTLINE + SECTION-AWARE BLOCK EXTRACTION")
    print("=" * 80)
    print()

    print(
        f"Input PDF: {input_path}"
    )

    # --------------------------------------------------------
    # 1. Extract bookmarks
    # --------------------------------------------------------

    print()
    print("1. Extracting PDF bookmarks...")

    sections = extract_bookmarks(doc)

    print(
        f"   Found {len(sections)} bookmarks."
    )

    # --------------------------------------------------------
    # 2. Extract text and split native blocks at bookmarks
    # --------------------------------------------------------

    print()
    print(
        "2. Extracting text blocks with line-level geometry and forward section state..."
    )

    blocks = extract_section_aware_blocks(
        doc,
        sections
    )

    print(
        f"   Created {len(blocks)} section-aware blocks."
    )
    print(
        "   Section assignment uses a forward current-section/next-boundary state machine."
    )

    # --------------------------------------------------------
    # 3. Assign child blocks to sections
    # --------------------------------------------------------

    print()
    print("3. Mapping blocks to sections...")

    blocks, ordered_sections = assign_blocks_to_sections(
        blocks,
        sections
    )

    # --------------------------------------------------------
    # 4. Build hierarchy
    # --------------------------------------------------------

    print()
    print("4. Building section hierarchy...")

    ordered_sections = build_structure_tree(
        ordered_sections
    )

    # --------------------------------------------------------
    # 5. Write TXT
    # --------------------------------------------------------
    os.makedirs(f"{OUTPUT_PATH}/{payer}/output",exist_ok=True)
    os.makedirs(f"{OUTPUT_PATH}/{payer}/jsons",exist_ok=True)
    
    txt_path = f"{OUTPUT_PATH}/{payer}/output/{doc_name}.txt"
    json_path = f"{OUTPUT_PATH}/{payer}/jsons/{doc_name}.json"


    print()
    print("5. Writing structure TXT...")

    write_structure_txt(
        ordered_sections,
        txt_path
    )

    # --------------------------------------------------------
    # 6. Write JSON
    # --------------------------------------------------------

    print()
    print("6. Writing JSON...")

    write_json(
        input_path,
        doc,
        blocks,
        ordered_sections,
        json_path
    )

    # --------------------------------------------------------
    # 7. Diagnostic summary
    # --------------------------------------------------------

    print_section_summary(
        ordered_sections,
        blocks
    )

    # --------------------------------------------------------
    # Final
    # --------------------------------------------------------

    print()
    print("=" * 80)
    print("OUTPUT")
    print("=" * 80)

    print()
    print("Structure tree:")
    print(
        f"  {txt_path}"
    )

    print()
    print("JSON:")
    print(
        f"  {json_path}"
    )

    print()
    print("Done.")


# ============================================================
# RUN
# ============================================================

if __name__ == "__main__":
    main()