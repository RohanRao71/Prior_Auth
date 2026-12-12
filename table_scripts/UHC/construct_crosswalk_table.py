import json
import os
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[2].as_posix()  # project root

with open(f"{BASE_DIR}/table_scripts/UHC/extracted_jsons/extracted_crosswalk_table.json", "r", encoding="utf-8") as f:
    data = json.load(f)

output={}

headers_found=False
n_cols=len(data[0]["cells"])
column_headers=[""]*n_cols

for item in data:
    if item["row"]==0 or item["row"]==1:
        for col_header_id in range(len(item["cells"])):
            if not item["cells"][col_header_id]:
                continue
            column_headers[col_header_id]=item["cells"][col_header_id].replace("\n","")

    else:
        curr_row=[val for val in item["cells"]]
        temp=dict(zip(column_headers,curr_row))
        output[temp[column_headers[0]]]=temp

os.makedirs(f"{BASE_DIR}/table_scripts/UHC/constructed_table",exist_ok=True)
with open(f"{BASE_DIR}/table_scripts/UHC/constructed_table/Crosswalk.json", "w", encoding="utf-8") as f:
    json.dump(output,f,indent=4)
        