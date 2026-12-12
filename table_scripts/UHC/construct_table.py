import json
import os
import pandas as pd
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[2].as_posix()  # project root
input_path=f"{BASE_DIR}/table_scripts/UHC/constructed_table/output.json"
with open(input_path, "r", encoding="utf-8") as f:
    data = json.load(f)

all_rows=[]
column_headers=data[-1]
num_cols=len(column_headers)

for table in data:
    rows=[]
    curr_row=[""]*num_cols
    i=0
    for cell in table:
        #print(curr_row)
        if isinstance(cell,str):
            continue
        curr_col_id=cell["coords"][1]
        if curr_col_id>=num_cols:
          curr_col_id=num_cols-1
        curr_row_id=cell["coords"][0]
        if cell["coords"][0]==0:
            curr_row_header=0
            continue
        else:
            if cell["coords"][1]==0 and cell["coords"][0]>curr_row_header:
                curr_row_header=curr_row_id
                rows.append(curr_row)
                curr_row=[""]*num_cols
                curr_row[curr_col_id]+=f" {cell["text"]} "
                continue
            if curr_row_id==curr_row_header:
                curr_row[curr_col_id]+=f" {cell["text"]} "
                
            elif curr_row_id>curr_row_header:
                rows.append(curr_row)
                print(f"Entered elif - {cell["cell_id"]} - {curr_row_header} - {curr_row_id}")
                curr_row=[""]*num_cols
                curr_row[curr_col_id]+=f" {cell["text"]} "
    rows.append(curr_row)
        #print(len(rows))
    all_rows.append(rows)

final_rows=[]
for item in all_rows:
    for row in item:
        if row==["","",""]:
            continue
        final_rows.append(row)
#print(column_headers)
print(len(final_rows))
print(len(final_rows[0]))


df = pd.DataFrame(data=final_rows,columns=column_headers)

df.to_csv(f"{BASE_DIR}/table_scripts/UHC/constructed_table/table.csv",index=False)