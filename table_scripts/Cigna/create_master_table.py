import pandas as pd
import json
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[2].as_posix()  # project root

def main(payer):
    with open(f"{BASE_DIR}/workflow/{payer}/table_files/extracted_master_table/extracted_table.json", "r", encoding="utf-8") as f:
        data=json.load(f)

    
    first = data[0].get("data")[0]
    #for item in first:
    #   columns.append(first.get(item).strip(" ").replace("\u00ae","").replace("\n",""))
    columns=["program","category","cpt","procedure","pa_requirement","platform","external_notation"]

    output=[]
    for curr in data:
        curr_data=curr.get("data")
        for curr_row in curr_data:
            vals=list(curr_row.values())
            new_vals=[i.strip(" ").replace("\u00ae","").replace("\n","") for i in vals]
            if new_vals==columns:
                continue
            temp_dict=dict(zip(columns,new_vals))
            output.append(temp_dict)

    final_output={item["cpt"]:item for item in output}

    with open(f"{BASE_DIR}/workflow/{payer}/Master_table.json", "w", encoding="utf-8") as f:
        json.dump(final_output,f,indent = 4)


