import camelot
import pandas as pd
import json
import os

def main(input_path,payer,is_master_table):


    pdf_path = input_path
    
    doc_name=pdf_path.split(".")[0].split("/")[-1]
    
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


    if is_master_table:
        
        output_path = f"/home/boston/Projects/PDF_structure/workflow/{payer}/table_files/extracted_master_table"
        os.makedirs(output_path,exist_ok=True)
        with open(output_path,"w") as f:
            json.dump(json_output,f,indent=4)

    else:
        json_path = f"/home/boston/Projects/PDF_structure/workflow/{payer}/table_files/output_jsons"
        os.makedirs(json_path,exist_ok=True)
        with open(f"{json_path}/{doc_name}.json", "w", encoding="utf-8") as f:
            json.dump(
                json_output,
                f,
                indent=4,
                ensure_ascii=False
            )


    print(f"Extracted {len(tables)} tables")
    print(f"CSV rows: {len(all_rows)}")