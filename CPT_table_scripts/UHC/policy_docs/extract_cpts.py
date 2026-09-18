import json
import os

input_path="/home/boston/Projects/PDF_structure/CPT_table_scripts/UHC/policy_docs/extracted_tables"

output={}

for item in os.listdir(input_path):
    full_path = os.path.join(input_path,item)
    doc_name=item.split(".")[0].split("/")[-1]

    
    column_headers=[]
    with open(full_path,"r") as f:
        data = json.load(f)

    curr_table=-1
    
    for item in data:
        if len(item["cells"])!=2:
            continue
        if item["cells"][0] == "CPT Code" and item["cells"][1] == "Description":
            curr_table=item["table"]
            column_headers.extend(item["cells"])

        elif item["cells"][0] == "HCPCS Code" and item["cells"][1] == "Description":
            curr_table=item["table"]
            column_headers.extend(item["cells"])

        if item["table"]==curr_table:
            temp=[i for i in item["cells"]]
            temp_dict=dict(zip(column_headers,temp))
            temp_dict["source"]=doc_name    
            output[temp[0]]=temp_dict

with open("/home/boston/Projects/PDF_structure/CPT_table_scripts/UHC/policy_docs/CPT_map.json","w") as f:
    json.dump(output,f,indent=4)