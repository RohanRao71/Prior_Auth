import json
import os
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[1].as_posix()  # project root

def main():
    payer_companies=["UHC","Cigna"]
    path = f"{BASE_DIR}/pipeline"
    output_paths=[f"{path}/{i}/output_jsons/section_jsons" for i in payer_companies]
    input_paths=[f"{path}/{i}/output_jsons/block_jsons" for i in payer_companies]
    for id in range(len(input_paths)):
        input_path=input_paths[id]
        for item in os.listdir(input_path):
            full_name = os.path.join(input_path,item)
            id_name = Path(full_name).name.split(".")[0].split("blocks_")[-1]
            print(full_name)
            with open(full_name, "r", encoding="utf-8") as curr_f:
                data =json.load(curr_f)
            output={}
            sections=[]
            stack=[]
            counter=0
            for block in data["blocks"]:
                if block["type"]!="section_header":
                    continue
                level=block["level"]
            #  if level<3:
                section = {
                    "id":f"S{counter}",
                    "title":block["text"],
                    "level":block["level"],
                    "parent_id":None,
                    "source_blocks":[block["id"]],
                    "visible":True
                    }
                '''else:
                    section = {
                        "id":f"S{counter}",
                        "title":block["text"],
                        "level":block["level"],
                        "parent_id":None,
                        "source_blocks":[block["id"]],
                        "visible":False
                    }'''
                counter=counter+1

                while stack and stack[-1]["level"] >= level:
                    stack.pop()


                if stack:
                    section["parent_id"] = stack[-1]["id"]

                sections.append(section)
                stack.append(section)

                output["document"]=data["document"]
                output["sections"]=sections
            with open(f"{output_paths[id]}/sections_{id_name}.json", "w", encoding="utf-8") as sections_file:
                json.dump(output,sections_file,indent=4)

if __name__=="__main__":
    main()