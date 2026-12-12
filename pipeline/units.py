import json
import os
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[1].as_posix()  # project root


def main():
    
    '''blocks_input_path = f"{BASE_DIR}/output_jsons/mapped_blocks"
    sections_input_path=f"{BASE_DIR}/output_jsons/mapped_sections"'''
    payer_companies=["UHC","Cigna"]
    path = f"{BASE_DIR}/pipeline"

    blocks_input_paths=[f"{path}/{i}/output_jsons/mapped_blocks" for i in payer_companies]
    sections_input_paths=[f"{path}/{i}/output_jsons/mapped_sections" for i in payer_companies]
    
    output_paths=[f"{path}/{i}/output_jsons/units_jsons" for i in payer_companies]

    for id in range(len(blocks_input_paths)):
        blocks_input_path=blocks_input_paths[id]
        sections_input_path=sections_input_paths[id]
        block_file_paths=[]
        section_file_paths=[]
        for item in os.listdir(blocks_input_path):
            path = os.path.join(blocks_input_path,item)
            block_file_paths.append(path)

        for item in os.listdir(sections_input_path):
            path = os.path.join(sections_input_path,item)
            section_file_paths.append(path)

        section_file_paths.sort()
        block_file_paths.sort()

        print(section_file_paths)
        print("\n")
        print(block_file_paths)

        for i in range(len(block_file_paths)):
            with open(block_file_paths[i], "r", encoding="utf-8") as f:
                block_data=json.load(f)
            with open(section_file_paths[i], "r", encoding="utf-8") as f:
                section_data=json.load(f)
            
            id_name= Path(section_file_paths[i]).name.split(".")[0].split("sections_")[-1]
            print(id_name)
            blocks=block_data["blocks"]
            sections=section_data["sections"]

            section_lookup = {}

            for section in sections:
                section_lookup[section["id"]]=section
                section_lookup[section["id"]]["child_blocks"]=[]

            for sec in sections:
                sec["child_blocks"]=[]

            '''for section in section_lookup:
                parent_id = section_lookup[section]["parent_id"]
                if not parent_id:
                    continue
                section_lookup[parent_id]["child_blocks"].append(section)'''

            for block in block_data["blocks"]:
                if block["type"] == "section_header":
                    continue
                if not block["parent_section_id"]:continue
                section_lookup[block["parent_section_id"]]["child_blocks"].append(block["id"])
            final_sections=[]
            for sec_id in section_lookup:
                final_sections.append(section_lookup[sec_id])
            section_data["sections"] = final_sections
            with open(f"{output_paths[id]}/units_{id_name}.json", "w", encoding="utf-8") as output_file:
                json.dump(section_data,output_file,indent=4)

if __name__=="__main__":
    main()