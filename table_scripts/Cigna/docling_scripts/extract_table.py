import pandas as pd
import json
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[3].as_posix()  # project root

with open(f"{BASE_DIR}/Master_table_md/table.md", "r", encoding="utf-8") as file:
    data=file.read()

lines = data.splitlines()


rows=[]
column_names=[]

columns_found = False

for line in lines:

    if "|" not in line:
        continue
    if not columns_found:
        fields = line.split("|")
        temp_column_names = [i.strip() for i in fields if i.strip()]
        column_names=[i.replace("\u00ae","") for i in temp_column_names]
        print(column_names)
        columns_found=True
        continue
    row_fields = line.split("|")
    cleaned_row_fields = row_fields[1:len(row_fields)-1]
    row = [i.strip() for i in cleaned_row_fields]
    for i in range(len(row)):
        temp_split=row[i].split(" ")
        n=len(temp_split)
        if n==1:continue
        print(n)
        print(temp_split)
        if temp_split[0:n//2]==temp_split[n//2:]:
            row[i] = " ".join(temp_split[0:n//2])
    rows.append(row)
print(len(rows))
print(rows[3])

output_dict = {}
row_format = {}



for row in range(len(rows)):
    temp={}
    for col in range(len(column_names)):
        temp[column_names[col].lower()  ]=rows[row][col]
    output_dict[str(row)]=temp
print(output_dict["3"])

with open(f"{BASE_DIR}/table_scripts/extracted_table_json.json", "w", encoding="utf-8") as json_file:
    json.dump(output_dict,json_file,indent=4)

