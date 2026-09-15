import pymupdf
import pandas as pd
import json
import os

pdf_path = "/home/boston/Projects/PDF_structure/CPT_table_scripts/UHC/input/UHC_Master_Table.pdf"

csv_path = "/home/boston/Projects/PDF_structure/CPT_table_scripts/UHC/constructed_table/output.csv"
json_path = "/home/boston/Projects/PDF_structure/CPT_table_scripts/UHC/extracted_jsons/UHC_Master_Table.json"

doc = pymupdf.open(pdf_path)

all_rows = []

for page_num, page in enumerate(doc, start=1):

    # Try text-based detection for borderless/unclear tables
    finder = page.find_tables(strategy="text")

    for table_num, table in enumerate(finder.tables, start=1):

        rows = table.extract()

        for row_num, row in enumerate(rows, start=1):

            # Skip completely empty rows
            if not any(cell and cell.strip() for cell in row):
                continue

            all_rows.append({
                "page": page_num,
                "table": table_num,
                "row": row_num,
                "cells": row
            })


doc.close()


# -------------------------
# Save JSON
# -------------------------

with open(json_path, "w", encoding="utf-8") as f:
    json.dump(
        all_rows,
        f,
        indent=4,
        ensure_ascii=False
    )


# -------------------------
# Save CSV
# -------------------------

# Determine maximum number of columns
max_columns = max(
    len(row["cells"])
    for row in all_rows
)

csv_rows = []

for row in all_rows:

    cells = row["cells"]

    csv_row = {
        "page": row["page"],
        "table": row["table"],
        "row": row["row"]
    }

    for i in range(max_columns):
        csv_row[f"column_{i + 1}"] = (
            cells[i].strip()
            if i < len(cells) and cells[i]
            else ""
        )

    csv_rows.append(csv_row)


df = pd.DataFrame(csv_rows)

df.to_csv(
    csv_path,
    index=False,
    encoding="utf-8"
)


print(f"Saved JSON: {json_path}")
print(f"Saved CSV:  {csv_path}")
print(f"Extracted rows: {len(all_rows)}")