import json
import os
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[1].as_posix()  # project root

def main():

    '''blocks_input_path = f"{BASE_DIR}/output_jsons/mapped_blocks"
    sections_input_path=f"{BASE_DIR}/output_jsons/units_jsons"

    output_path=f"{BASE_DIR}/output_jsons/merged_jsons/"
    block_file_paths=[]
    section_file_paths=[]'''

    payer_companies=["UHC","Cigna"]
    path = f"{BASE_DIR}/pipeline"

    blocks_input_paths=[f"{path}/{i}/output_jsons/mapped_blocks" for i in payer_companies]
    sections_input_paths=[f"{path}/{i}/output_jsons/units_jsons" for i in payer_companies]
    
    output_paths=[f"{path}/{i}/output_jsons/merged_jsons" for i in payer_companies]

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
            curr_id_name = section_data["document"]["filename"].split(".")[0].split("Cigna_")[-1]
            final_json={}
            final_json["document"]=block_data["document"]
            final_json["blocks"]=block_data["blocks"]
            final_json["sections"]=section_data["sections"]

            with open(f"{output_paths[id]}/merged_{curr_id_name}.json", "w", encoding="utf-8") as output_file:
                json.dump(final_json,output_file,indent=4)
            print(f"Created merged json for {curr_id_name}")

if __name__=="__main__":
    main()