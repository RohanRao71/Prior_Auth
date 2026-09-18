import json
import os

with open("/home/boston/Projects/PDF_structure/CPT_table_scripts/Cigna/Master_table.json","r") as file:
    data = json.load(file)

code_map={}

for item in data:
    curr=data[item]
    cpt=curr["CPT Code"]
    program=curr["Program"]
    procedure=curr.get("CPT Code Description",None)
    if len(program.split(" "))>1:
        programs = program.split(" ")
        program = "_".join(programs)
    if not program:
        program=last_program
    
    if(len(cpt.split(" "))>1):
        cpts=cpt.split(" ")
        #programs=program.split(" ")
        print(cpts)
        #print(programs)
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


with open("/home/boston/Projects/PDF_structure/CPT_table_scripts/Cigna/CPT_map.json","w") as file:
    json.dump(code_map,file,indent=4)


input_path="/home/boston/Projects/PDF_structure/pipeline/Cigna/output_jsons/final_jsons"

with open("/home/boston/Projects/PDF_structure/CPT_table_scripts/Cigna/CPT_map.json","r") as file:
    master_map=json.load(file)
code_mapping={}
for code_i in master_map:
    code_mapping[code_i]=master_map[code_i]
for f in os.listdir(input_path):
    full_path=os.path.join(input_path,f)
    doc_name = f.split(".")[0].split("/")[-1].split("final_")[-1]
    with open(full_path,"r") as f:
        data=json.load(f)
    print(doc_name)
    if len(data["CPT_codes"])==0:
        continue
    for item in data["CPT_codes"]:
        if item[0][0]=='+':
            new_item = item[0][1:]
        else:
            new_item = item[0]
        print(item)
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

    print(len(data["CPT_codes"]))
    
print(len(code_mapping))
for code in code_mapping:
    master_map[code]=code_mapping[code]

with open("/home/boston/Projects/PDF_structure/CPT_table_scripts/Cigna/CPT_map.json","w") as file:
    json.dump(master_map,file,indent=4)
