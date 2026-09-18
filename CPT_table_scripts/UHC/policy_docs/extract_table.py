import json
import os
import camelot
import pandas as pd

input_path = "/home/boston/Projects/PDF_structure/CPT_table_scripts/UHC/policy_docs/input_pdfs"
output_path = "/home/boston/Projects/PDF_structure/CPT_table_scripts/UHC/policy_docs/extracted_tables"

for item in os.listdir(input_path):
    pdf_path = os.path.join(input_path,item)
    doc_name = item.split(".")[0].split("/")[-1]
    print(doc_name)

    tables = camelot.read_pdf(
        pdf_path,
        pages="all",
        flavor = "lattice"
    )

    all_rows = []
    json_output = []

    for table_num, table in enumerate(tables, start=1):

        df = table.df

        df = df.dropna(how="all")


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



    csv_df = pd.DataFrame(all_rows)

    csv_df.to_csv(
        f"/home/boston/Projects/PDF_structure/CPT_table_scripts/UHC/policy_docs/extracted_csvs/{doc_name}.csv",
        index=False
    )

    with open(f"{output_path}/{doc_name}.json", "w", encoding="utf-8") as f:
        json.dump(
            json_output,
            f,
            indent=4,
            ensure_ascii=False
        )


    print(f"Extracted {len(tables)} tables")
    print(f"CSV rows: {len(all_rows)}")