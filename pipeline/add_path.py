import json
import os
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[1].as_posix()  # project root

def main():
        
    payer_companies=["UHC","Cigna"]
    path = f"{BASE_DIR}/pipeline"
    output_paths=[f"{path}/{i}/output_jsons/mapped_sections" for i in payer_companies]
    input_paths=[f"{path}/{i}/output_jsons/section_jsons" for i in payer_companies]
    for id in range(len(input_paths)):
        input_path=input_paths[id]
        for item in os.listdir(input_path):
            full_path=os.path.join(input_path,item)
            id_name= Path(full_path).name.split(".")[0].split("sections_")[-1]

            with open(full_path, "r", encoding="utf-8") as blocks_json:
                section_data = json.load(blocks_json)

            section_parent_paths={}

            section_parent_paths["document"] = section_data["document"]

            section_lookup = {section["id"]:section for section in section_data["sections"]}
            #print(section_lookup.keys())
            for sec_id in section_lookup:
                curr=sec_id
                path=""
                list_path=[]
                list_path.append(sec_id)
                while section_lookup[curr]["parent_id"] is not None:
                    list_path.append(section_lookup[curr]["parent_id"])
                    curr = section_lookup[curr]["parent_id"]

                list_path.reverse()
                list_path_titles = [section_lookup[id]["title"] for id in list_path]
                path = " > ".join(list_path_titles)
                section_data["sections"]
                section_parent_paths[sec_id] = {
                    "path_list_ids":list_path,
                    "path_list":list_path_titles,
                    "path":path
                }


            for sec in section_data["sections"]:
                curr_id=sec["id"]
                sec["path_list_ids"]=section_parent_paths[curr_id]["path_list_ids"]
                sec["path_list"]=section_parent_paths[curr_id]["path_list"]
                sec["path"]=section_parent_paths[curr_id]["path"]

            with open(f"{output_paths[id]}/sections_{id_name}.json", "w", encoding="utf-8") as sections_file:
                json.dump(section_data,sections_file,indent=4)
                #print(list_path)
if __name__=="__main__":
    main()