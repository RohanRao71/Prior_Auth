import json
import os
import camelot
import pandas as pd
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[3].as_posix()  # project root

input_path = f"{BASE_DIR}/table_scripts/UHC/policy_docs/input_pdfs"
output_path = f"{BASE_DIR}/table_scripts/UHC/policy_docs/extracted_tables"
os.makedirs(output_path,exist_ok=True)

for item in os.listdir(input_path):
    pdf_path = os.path.join(input_path,item)
    doc_name = Path(item).name.split(".")[0]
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

        # Remove completely empty rows
        df = df.dropna(how="all")

        page_data = []

        for _, row in df.iterrows():

            row_data = {
                str(col_num): value
                for col_num, value in enumerate(row.tolist())
            }

            page_data.append(row_data)

        json_output.append({
            "page": table.page,
            "data": page_data
        })



    with open(f"{output_path}/{doc_name}.json", "w", encoding="utf-8") as f:
        json.dump(
            json_output,
            f,
            indent=4,
            ensure_ascii=False
        )


    print(f"Extracted {len(tables)} tables")
    print(f"CSV rows: {len(all_rows)}")