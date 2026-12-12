import json
import os
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[2].as_posix()  # project root

def main(payer):

    cpt_map_path = f"{BASE_DIR}/workflow/{payer}/CPT_map.json"
    master_table_path = f"{BASE_DIR}/workflow/{payer}/Master_table.json"
    
    with open(master_table_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    code_map={}

    for item in data:
        curr=data[item]
        cpt=curr["cpt"]
        program=curr["program"]
        procedure=curr.get("procedure",None)
        if len(program.split(" "))>1:
            programs = program.split(" ")
            program = "_".join(programs)
        if not program:
            program=last_program
        
        if(len(cpt.split(" "))>1):
            cpts=cpt.split(" ")
            #programs=program.split(" ")
            for curr_i in range(len(cpts)):
                code_map[cpts[curr_i]]=[]
                code_map[cpts[curr_i]].append(program)
        else:
            code_map[cpt]={
                "cpt":cpt,
                "procedure":procedure,
                "programs":[]
            }
            code_map[cpt]["programs"].append(program)
        last_program =program


    with open(cpt_map_path, "w", encoding="utf-8") as file:
        json.dump(code_map,file,indent=4)


    input_path=f"{BASE_DIR}/workflow/{payer}/jsons"

    with open(cpt_map_path, "r", encoding="utf-8") as file:
        master_map=json.load(file)

    code_mapping={}
    for code_i in master_map:
        code_mapping[code_i]=master_map[code_i]
    for f in os.listdir(input_path):
        full_path=os.path.join(input_path,f)
        doc_name = Path(f).name.split(".")[0]
        with open(full_path, "r", encoding="utf-8") as f:
            data=json.load(f)
        if len(data["CPT_codes"])==0:
            continue
        for item in data["CPT_codes"]:
            if item[0][0]=='+':
                new_item = item[0][1:]
            else:
                new_item = item[0]
            procedure=item[1]
            try:
                code_mapping[new_item]["programs"].append(doc_name)
            except:
                code_mapping[new_item]={
                    "cpt":new_item,
                    "procedure":procedure,
                    "programs":[]
                }
                code_mapping[new_item]["programs"].append(doc_name)

    for code in code_mapping:
        master_map[code]=code_mapping[code]

    with open(cpt_map_path, "w", encoding="utf-8") as file:
        json.dump(master_map,file,indent=4)
