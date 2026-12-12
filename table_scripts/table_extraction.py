import camelot
import pandas as pd
import json
import os
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[1].as_posix()  # project root

def main(input_path,payer,is_master_table):


    pdf_path = input_path
    
    doc_name=Path(input_path).name.split(".")[0]
    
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


    if is_master_table:
        output_path = f"{BASE_DIR}/workflow/{payer}/table_files/extracted_master_table"
        os.makedirs(output_path,exist_ok=True)
        with open(f"{output_path}/extracted_table.json", "w", encoding="utf-8") as f:
            json.dump(json_output,f,indent=4)

    else:
        json_path = f"{BASE_DIR}/workflow/{payer}/table_files/output_jsons"
        os.makedirs(json_path,exist_ok=True)
        print(f"Saving table json in {json_path}/{doc_name}.json")
        with open(f"{json_path}/{doc_name}.json", "w", encoding="utf-8") as f:
            json.dump(
                json_output,
                f,
                indent=4,
                ensure_ascii=False
            )


    print(f"Extracted {len(tables)} tables")
    print(f"CSV rows: {len(all_rows)}")