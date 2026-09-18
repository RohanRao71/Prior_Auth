import camelot
import pandas as pd
import json

pdf_path = "/home/boston/Projects/PDF_structure/CPT_table_scripts/UHC/input/Crosswalk_Table.pdf"

tables = camelot.read_pdf(
    pdf_path,
    pages="all",
    flavor = "lattice"
)

all_rows = []
json_output = []

for table_num, table in enumerate(tables, start=1):

    df = table.df

    # Remove completely empty rows
    df = df.dropna(how="all")

    # Convert DataFrame rows to dictionaries
    for row_num, row in df.iterrows():

        row_data = {
            "page": table.page,
            "table": table_num,
            "row": row_num,
            "cells": row.tolist()
        }

        json_output.append(row_data)

        # For CSV
        all_rows.append({
            "page": table.page,
            "table": table_num,
            "row": row_num,
            **{
                f"column_{i}": value
                for i, value in enumerate(row.tolist())
            }
        })


# -------------------------
# Save CSV
# -------------------------

csv_df = pd.DataFrame(all_rows)

csv_df.to_csv(
    "/home/boston/Projects/PDF_structure/CPT_table_scripts/UHC/constructed_table/output.csv",
    index=False
)


# -------------------------
# Save JSON
# -------------------------

with open("/home/boston/Projects/PDF_structure/CPT_table_scripts/UHC/extracted_jsons/extracted_crosswalk_table.json", "w", encoding="utf-8") as f:
    json.dump(
        json_output,
        f,
        indent=4,
        ensure_ascii=False
    )


print(f"Extracted {len(tables)} tables")
print(f"CSV rows: {len(all_rows)}")