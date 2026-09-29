import json
import os

input_path = "/home/boston/Projects/PDF_structure/tests/output.json"

with open(input_path,"r") as f:
    data = json.load(f)

output=[]

counter=1

for item in data:
    item["case_id"] = f"C{counter}"
    counter=counter+1

with open(input_path,"w") as f:
    json.dump(data,f,indent=4)