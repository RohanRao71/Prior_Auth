import json 
import os

input_path = "/home/boston/Projects/PDF_structure/UHC/output_table_json"

for item in os.listdir(input_path):
    full_path = os.path.join(input_path,item)
    doc_name = item.split(".")[0].split("/")[-1]

    sections=[]
    blocks=[]
    scounter=1
    bcounter=1

    with open(full_path,"r") as f:
        data = json.load(f)
    for item in data:
        sections.append({
            "id":f"S{scounter}",
            "title"
        })