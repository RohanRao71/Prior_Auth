import json
import os
import re

path = "/home/boston/Projects/PDF_structure/CPT_table_scripts/Cigna/output_jsons"

for item in os.listdir(path):

    codes=[]

    full_path = os.path.join(path,item)
    doc_name=item.split(".")[0].split("Cigna_")[-1]

    with open(full_path,"r") as f:
        data = json.load(f)

    for page in data:
        for row in page["data"]:
            value1 = row.get("1","").strip()
            value2=row.get("2","").strip()
            if not value1 and not value2:
                continue
            if value1 and value1[0]=="+":
                new_value1=value1[1:]
            else: new_value1=value1
            if value2 and value2[0]=="+" :
                new_value2=value2[1:]
            else: new_value2=value2
            if new_value1 and new_value1.isdigit():
                codes.append((value1,value2))
            elif new_value1 and new_value1[0].isalpha() and new_value1[1:5].isdigit():
                codes.append((value1,value2))
            elif new_value1 and new_value1[-1].isalpha() and new_value1[0:4].isdigit():
                codes.append((value1,value2))
            if new_value2 and new_value2.isdigit():
                codes.append(value2)
            elif new_value2 and new_value2[0].isalpha() and new_value2[1:5].isdigit():
                codes.append(value2)
            elif new_value2 and new_value2[-1].isalpha() and new_value2[0:4].isdigit():
                codes.append(value2)
    print(codes)

    with open(f"/home/boston/Projects/PDF_structure/pipeline/Cigna/output_jsons/merged_jsons/merged_{doc_name}.json","r") as f:
        merged_data=json.load(f)

    merged_data["CPT_codes"]=codes
    with open(f"/home/boston/Projects/PDF_structure/pipeline/Cigna/output_jsons/final_jsons/final_{doc_name}.json","w") as f:
        json.dump(merged_data,f,indent=4)
            #codes.append(curr["1"])