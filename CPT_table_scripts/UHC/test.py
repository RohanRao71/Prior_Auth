import fitz
import re
import csv
import json
import os
import sys


# ============================================================
# CONFIG
# ============================================================

PDF_PATH = "/home/boston/Projects/PDF_structure/CPT_table_scripts/UHC/input/UHC_Master_Table.pdf"

OUTPUT_JSON = "/home/boston/Projects/PDF_structure/CPT_table_scripts/UHC/constructed_table/UHC_Master_Table.json"
OUTPUT_CSV = "/home/boston/Projects/PDF_structure/CPT_table_scripts/UHC/constructed_table/UHC_Master_Table.csv"


# CPT / HCPCS
# Examples:
#   23470
#   J0885
#   E2103
#   L8600
#   Q5125
#   0569T
CODE_RE = re.compile(
    r"(?<![A-Z0-9])"
    r"(\d{5}|[A-Z]\d{4}|\d{4}T)"
    r"\*{0,2}"
    r"(?![A-Z0-9])"
)

# HCPCS/code ranges such as J9000-J9999
RANGE_RE = re.compile(
    r"\b"
    r"([A-Z]\d{4}\s*[–-]\s*[A-Z]?\d{4})"
    r"\b"
)

# ICD-10 examples:
# I70.221
# C50.019
# T82.818A
ICD_RE = re.compile(
    r"\b[A-TV-Z]\d{2}\.\d{1,4}[A-Z0-9]*\b"
)


# ============================================================
# BASIC HELPERS
# ============================================================

def clean_text(text):
    """Normalize whitespace but preserve useful text."""
    if not text:
        return ""

    text = text.replace("\xa0", " ")
    text = re.sub(r"[ \t]+", " ", text)
    return text.strip()


def is_code(text):
    """Return True if text contains a CPT/HCPCS code."""
    return bool(CODE_RE.search(text))


def extract_codes(text):
    """
    Extract CPT/HCPCS codes from text.

    Returns:
        list of strings
    """
    codes = []

    for match in CODE_RE.finditer(text):
        code = match.group(1)
        if code not in codes:
            codes.append(code)

    return codes


def extract_ranges(text):
    """Extract code ranges without expanding them."""
    return [
        clean_text(x)
        for x in RANGE_RE.findall(text)
    ]


def remove_codes(text):
    """Remove CPT/HCPCS codes from a text string."""
    text = CODE_RE.sub("", text)
    text = RANGE_RE.sub("", text)
    return clean_text(text)


def has_meaningful_bold(span):
    """
    A span may technically have a bold flag even when it only
    contains whitespace. Only consider it bold if it has
    meaningful text.
    """
    text = clean_text(span.get("text", ""))

    if not text:
        return False

    # PyMuPDF font flags:
    # bit 4 (16) = bold
    flags = span.get("flags", 0)

    return bool(flags & 16)


def line_is_bold(line):
    """
    True if the line contains meaningful bold text.
    """
    spans = line.get("spans", [])

    meaningful = [
        s for s in spans
        if clean_text(s.get("text", ""))
    ]

    if not meaningful:
        return False

    return any(has_meaningful_bold(s) for s in meaningful)


def line_text(line):
    return clean_text(
        "".join(
            span.get("text", "")
            for span in line.get("spans", [])
        )
    )


def line_bbox(line):
    """
    Return the bounding box of a line.
    """
    spans = line.get("spans", [])

    if not spans:
        return None

    x0 = min(s["bbox"][0] for s in spans)
    y0 = min(s["bbox"][1] for s in spans)
    x1 = max(s["bbox"][2] for s in spans)
    y1 = max(s["bbox"][3] for s in spans)

    return (x0, y0, x1, y1)


# ============================================================
# FIND TABLE HEADER
# ============================================================

def find_table_columns(page):
    """
    Find the approximate column boundaries from the table header.

    The UHC table has:

        Procedures and services
        Additional Information
        CPT® or HCPCS codes ...

    Instead of hard-coding x positions, derive them from the
    header whenever possible.
    """

    blocks = page.get_text("dict")["blocks"]

    procedure_x = None
    additional_x = None
    code_x = None

    for block in blocks:

        if "lines" not in block:
            continue

        for line in block["lines"]:

            text = line_text(line)

            if not text:
                continue

            lower = text.lower()

            bbox = line_bbox(line)

            if bbox is None:
                continue

            x0 = bbox[0]

            if "procedures and services" in lower:
                procedure_x = x0

            elif "additional information" in lower:
                additional_x = x0

            elif (
                "cpt" in lower
                and "hcpcs" in lower
            ):
                code_x = x0

    # Fallbacks based on the known UHC layout.
    #
    # These are only used if the header could not be detected.
    if procedure_x is None:
        procedure_x = 13

    if additional_x is None:
        additional_x = 130

    if code_x is None:
        code_x = 280

    return {
        "procedure_x": procedure_x,
        "additional_x": additional_x,
        "code_x": code_x,
    }


# ============================================================
# GET PAGE LINES
# ============================================================

def get_lines(page):
    """
    Convert PyMuPDF blocks into line objects.

    Each line contains:
        text
        bbox
        bold
    """

    blocks = page.get_text("dict")["blocks"]

    lines = []

    for block in blocks:

        if "lines" not in block:
            continue

        for line in block["lines"]:

            text = line_text(line)

            if not text:
                continue

            bbox = line_bbox(line)

            if bbox is None:
                continue

            lines.append({
                "text": text,
                "bbox": bbox,
                "bold": line_is_bold(line),
                "x0": bbox[0],
                "y0": bbox[1],
                "x1": bbox[2],
                "y1": bbox[3],
            })

    lines.sort(
        key=lambda x: (
            round(x["y0"], 1),
            x["x0"]
        )
    )

    return lines


# ============================================================
# TABLE START / END
# ============================================================

def find_table_start(page, lines):
    """
    Find the y coordinate where the actual table starts.
    """

    for line in lines:

        text = line["text"].lower()

        if (
            "procedures and services" in text
            or "additional information" in text
            or (
                "cpt" in text
                and "hcpcs" in text
            )
        ):
            return line["y0"]

    # Page 1 has text above the table.
    # Other pages generally begin directly with table content.
    if page.number == 0:
        return 390

    return 20


def find_table_end(page, lines):
    """
    Ignore footer material near the bottom of the page.
    """

    # UHC footer is generally around this region.
    page_height = page.rect.height

    return page_height - 45


# ============================================================
# PROCEDURE DETECTION
# ============================================================

def looks_like_procedure_heading(line, columns):
    """
    Identify procedure headings.

    UHC procedure headings are generally bold and located in
    the first column.

    We deliberately do NOT use:
        text.startswith("procedures and")

    because actual procedure titles such as:
        Sleep apnea procedures and surgeries

    exist in the table.
    """

    text = line["text"]

    if not text:
        return False

    if not line["bold"]:
        return False

    # Must be primarily in the first column.
    #
    # Allow a little tolerance around the boundary.
    if line["x0"] > columns["additional_x"] - 10:
        return False

    # Don't treat the table header itself as a procedure.
    lower = text.lower()

    if "procedures and services" == lower:
        return False

    if "additional information" == lower:
        return False

    if (
        "cpt" in lower
        and "hcpcs" in lower
    ):
        return False

    return True


# ============================================================
# PROCEDURE TITLE MERGING
# ============================================================

def merge_heading_lines(lines):
    """
    Merge consecutive bold heading lines.

    Example:

        Bone growth
        stimulator

    becomes:

        Bone growth stimulator

    Also handles:

        Breast reconstruction
        (non-mastectomy)
        (cont.)

    """

    merged = []

    current = None

    for line in lines:

        if not line["bold"]:

            if current is not None:
                merged.append(current)
                current = None

            merged.append(line)
            continue

        if current is None:

            current = dict(line)

        else:

            # Same general x position and reasonably close vertically.
            same_column = (
                abs(
                    line["x0"] -
                    current["x0"]
                ) < 15
            )

            close = (
                line["y0"] -
                current["y1"]
            ) < 35

            if same_column and close:

                current["text"] = clean_text(
                    current["text"]
                    + " "
                    + line["text"]
                )

                current["x1"] = max(
                    current["x1"],
                    line["x1"]
                )

                current["y1"] = line["y1"]

            else:

                merged.append(current)
                current = dict(line)

    if current is not None:
        merged.append(current)

    return merged


# ============================================================
# MAIN EXTRACTION
# ============================================================

def extract_pdf(pdf_path):

    doc = fitz.open(pdf_path)

    entries = []

    current = None

    for page_index, page in enumerate(doc):

        columns = find_table_columns(page)

        lines = get_lines(page)

        table_start = find_table_start(
            page,
            lines
        )

        table_end = find_table_end(
            page,
            lines
        )

        # Remove header/footer area.
        page_lines = [
            line
            for line in lines
            if line["y0"] >= table_start
            and line["y0"] <= table_end
        ]

        # ----------------------------------------------------
        # Process page line-by-line
        # ----------------------------------------------------

        for line in page_lines:

            text = line["text"]

            if not text:
                continue

            # Skip table headers.
            lower = text.lower()

            if (
                "procedures and services" in lower
                or "additional information" in lower
                or (
                    "cpt" in lower
                    and "hcpcs" in lower
                    and "codes" in lower
                )
            ):
                continue

            # ------------------------------------------------
            # Determine which column the line belongs to.
            # ------------------------------------------------

            x = line["x0"]

            if x < columns["additional_x"] - 10:

                column = "procedure"

            elif x < columns["code_x"] - 10:

                column = "additional"

            else:

                column = "codes"

            # ------------------------------------------------
            # Detect new procedure heading
            # ------------------------------------------------

            if (
                column == "procedure"
                and looks_like_procedure_heading(
                    line,
                    columns
                )
            ):

                # If there is an existing entry,
                # save it before starting the next one.
                if current is not None:

                    entries.append(current)

                current = {
                    "procedure": text,
                    "description": "",
                    "additional_information": "",
                    "code_notes": "",
                    "codes": [],
                    "code_ranges": [],
                    "source_pages": [],
                }

                if page_index + 1 not in current["source_pages"]:
                    current["source_pages"].append(
                        page_index + 1
                    )

                continue

            # ------------------------------------------------
            # If we haven't found a heading yet
            # ------------------------------------------------

            if current is None:
                continue

            # ------------------------------------------------
            # Track source page
            # ------------------------------------------------

            if page_index + 1 not in current["source_pages"]:
                current["source_pages"].append(
                    page_index + 1
                )

            # ------------------------------------------------
            # Extract codes from ANY relevant region
            #
            # Some codes occur in Additional Information.
            # ------------------------------------------------

            codes = extract_codes(text)
            ranges = extract_ranges(text)

            for code in codes:

                if code not in [
                    x["code"]
                    for x in current["codes"]
                ]:

                    footnote = ""

                    if re.search(
                        rf"\b{re.escape(code)}\*{{1,2}}\b",
                        text
                    ):
                        if "**" in text:
                            footnote = "**"
                        else:
                            footnote = "*"

                    current["codes"].append({
                        "code": code,
                        "footnote": footnote,
                        "page": page_index + 1
                    })

            for code_range in ranges:

                if code_range not in current["code_ranges"]:
                    current["code_ranges"].append(
                        code_range
                    )

            # ------------------------------------------------
            # Procedure column
            # ------------------------------------------------

            if column == "procedure":

                # Don't put pure codes into description.
                text_without_codes = remove_codes(text)

                if text_without_codes:

                    if current["description"]:
                        current["description"] += " "

                    current["description"] += (
                        text_without_codes
                    )

            # ------------------------------------------------
            # Additional information column
            # ------------------------------------------------

            elif column == "additional":

                text_without_codes = remove_codes(text)

                if text_without_codes:

                    if current["additional_information"]:
                        current["additional_information"] += " "

                    current["additional_information"] += (
                        text_without_codes
                    )

            # ------------------------------------------------
            # CPT/code column
            # ------------------------------------------------

            elif column == "codes":

                # Anything that isn't simply a code/range
                # can be treated as a code note.
                text_without_codes = remove_codes(text)

                if text_without_codes:

                    if current["code_notes"]:
                        current["code_notes"] += " "

                    current["code_notes"] += (
                        text_without_codes
                    )

        # ----------------------------------------------------
        # Continue into next page.
        #
        # IMPORTANT:
        # Do NOT finalize current here.
        #
        # A procedure can continue onto the next page.
        # ----------------------------------------------------

    # Final entry
    if current is not None:
        entries.append(current)

    doc.close()

    return entries


# ============================================================
# CLEANUP
# ============================================================

def clean_entries(entries):

    cleaned = []

    for entry in entries:

        entry["procedure"] = clean_text(
            entry["procedure"]
        )

        entry["description"] = clean_text(
            entry["description"]
        )

        entry["additional_information"] = clean_text(
            entry["additional_information"]
        )

        entry["code_notes"] = clean_text(
            entry["code_notes"]
        )

        # ----------------------------------------------------
        # Determine authorization requirement
        # ----------------------------------------------------

        info = (
            entry["additional_information"]
            + " "
            + entry["code_notes"]
        ).lower()

        if "prior authorization required" in info:

            entry["authorization_requirement"] = "Yes"

        elif "prior authorization is not required" in info:

            entry["authorization_requirement"] = "No"

        elif "prior authorization not required" in info:

            entry["authorization_requirement"] = "No"

        else:

            entry["authorization_requirement"] = ""

        # ----------------------------------------------------
        # Remove duplicate pages
        # ----------------------------------------------------

        entry["source_pages"] = sorted(
            set(entry["source_pages"])
        )

        cleaned.append(entry)

    return cleaned


# ============================================================
# WRITE JSON
# ============================================================

def write_json(entries, path):

    with open(
        path,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            entries,
            f,
            indent=2,
            ensure_ascii=False
        )


# ============================================================
# WRITE CSV
# ============================================================

def write_csv(entries, path):

    rows = []

    for entry in entries:

        if entry["codes"]:

            for code_info in entry["codes"]:

                rows.append({
                    "procedure":
                        entry["procedure"],

                    "authorization_requirement":
                        entry[
                            "authorization_requirement"
                        ],

                    "cpt_hcpcs_code":
                        code_info["code"],

                    "footnote":
                        code_info["footnote"],

                    "source_page":
                        code_info["page"],

                    "additional_information":
                        entry[
                            "additional_information"
                        ],

                    "code_notes":
                        entry["code_notes"],
                })

        else:

            # Preserve entries with no exact CPT codes.
            rows.append({
                "procedure":
                    entry["procedure"],

                "authorization_requirement":
                    entry[
                        "authorization_requirement"
                    ],

                "cpt_hcpcs_code":
                    "",

                "footnote":
                    "",

                "source_page":
                    ",".join(
                        map(
                            str,
                            entry["source_pages"]
                        )
                    ),

                "additional_information":
                    entry[
                        "additional_information"
                    ],

                "code_notes":
                    entry["code_notes"],
            })

    fieldnames = [
        "procedure",
        "authorization_requirement",
        "cpt_hcpcs_code",
        "footnote",
        "source_page",
        "additional_information",
        "code_notes",
    ]

    with open(
        path,
        "w",
        newline="",
        encoding="utf-8"
    ) as f:

        writer = csv.DictWriter(
            f,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(rows)


# ============================================================
# MAIN
# ============================================================

def main():

    if not os.path.exists(PDF_PATH):

        print(
            f"PDF not found: {PDF_PATH}"
        )

        sys.exit(1)

    print(
        f"Processing: {PDF_PATH}"
    )

    entries = extract_pdf(PDF_PATH)

    entries = clean_entries(entries)

    write_json(
        entries,
        OUTPUT_JSON
    )

    write_csv(
        entries,
        OUTPUT_CSV
    )

    code_count = sum(
        len(entry["codes"])
        for entry in entries
    )

    print()
    print("=" * 50)
    print("Extraction complete")
    print("=" * 50)
    print(
        f"Pages:    {len(fitz.open(PDF_PATH))}"
    )
    print(
        f"Entries:  {len(entries)}"
    )
    print(
        f"Codes:    {code_count}"
    )
    print()
    print(
        f"JSON: {OUTPUT_JSON}"
    )
    print(
        f"CSV:  {OUTPUT_CSV}"
    )


if __name__ == "__main__":
    main()