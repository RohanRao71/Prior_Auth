import json
import os
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[1].as_posix()  # project root

def main():

    payer_companies=["UHC","Cigna"]
    path = f"{BASE_DIR}/pipeline"
    output_paths=[f"{path}/{i}/output_jsons/mapped_blocks" for i in payer_companies]
    input_paths=[f"{path}/{i}/output_jsons/block_jsons" for i in payer_companies]
    for id in range(len(input_paths)):
        input_path=input_paths[id]
        for item in os.listdir(input_path):
            full_path=os.path.join(input_path,item)
            id_name= Path(full_path).name.split(".")[0].split("blocks_")[-1]

            with open(full_path, "r", encoding="utf-8") as blocks_json:
                block_data = json.load(blocks_json)


            section_counter=0

            current_section_sid=None
            for block in block_data["blocks"]:
                block["parent_section_id"]=None
            for block in block_data["blocks"]:
                if block["type"]=="section_header":
                    
                    current_section_sid=f"S{section_counter}"
                    section_counter=section_counter+1
                    continue
                
                block["parent_section_id"] = current_section_sid


            with open(f"{output_paths[id]}/mapped_{id_name}.json", "w", encoding="utf-8") as output:
                json.dump(block_data,output,indent=4)    

if __name__=="__main__":
    main()