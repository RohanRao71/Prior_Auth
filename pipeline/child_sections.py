import json 
import os
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[1].as_posix()  # project root

def main():
    #path=f"{BASE_DIR}/output_jsons/units_jsons"
    payer_companies=["UHC","Cigna"]
    path = f"{BASE_DIR}/pipeline"
    output_paths=[f"{path}/{i}/output_jsons/units_jsons" for i in payer_companies]
    input_paths=[f"{path}/{i}/output_jsons/units_jsons" for i in payer_companies]
    for id in range(len(input_paths)):
        input_path=input_paths[id]
        for item in os.listdir(input_path):
            full_path = os.path.join(input_path,item)

            with open(full_path, "r", encoding="utf-8") as file:
                data = json.load(file)

            sections=data["sections"]

            children = {}

            section_lookup = {section["id"]:section for section in sections}
            for section in section_lookup:
                section_lookup[section]["child_sections"]=[]

            for section in sections:

                parent_id = section["parent_id"]

                if parent_id not in children:
                    children[parent_id] = []

                children[parent_id].append(section["id"])
            
            for section_id in children:
                if section_id:
                    section_lookup[section_id]["child_sections"]=children[section_id]
            final_sections = [section_lookup[section] for section in section_lookup]

            data["sections"] = final_sections

            with open(full_path, "w", encoding="utf-8") as f:
                json.dump(data,f,indent=4)
        
        