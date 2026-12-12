import os
import json
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[3].as_posix()  # project root


def main():
    input_path = f"{BASE_DIR}/input"
    output_path = f"{BASE_DIR}/output_jsons/merged_jsons"
    os.makedirs(f"{BASE_DIR}/output_jsons/final_jsons",exist_ok=True)
    CPT_dict={}
    counter=1

    input_paths = []
    output_paths=[]

    for item in os.listdir(input_path):
        full_input_path = os.path.join(input_path,item)
        input_paths.append(full_input_path)

    for item in os.listdir(output_path):
        full_output_path = os.path.join(output_path,item)
        output_paths.append(full_output_path)

    input_paths.sort()
    output_paths.sort()
    print(input_paths)
    print(output_paths)

    for path_id in range(len(input_paths)):
        
        with open(input_paths[path_id], "r", encoding="utf-8") as f:
            input_data=json.load(f)
        with open(output_paths[path_id], "r", encoding="utf-8") as f:
            output_data = json.load(f)

        id_name = Path(input_paths[path_id]).name.split(".")[0].split("data_")[-1]
        tables = input_data["tables"]
        CPT_codes=[]
        for i in range(len(tables)):
            curr=tables[i]

            cells = curr["data"]["table_cells"]

            if cells[0]["text"]=="Code" and cells[0]["column_header"] and cells[1]["text"]=="Code Description/Definition" and cells[1]["column_header"]:
                col1_name=cells[0]["text"]
                col2_name=cells[1]["text"]
                curr=1
                codes_list=[]
                for item in range(2,len(cells)):
                    if curr==1:
                        codes_list.append(cells[item]["text"].split(" ")[0])
                        curr=2
                    else:
                        curr=1
                        continue
                CPT_codes.extend(codes_list)
            else:
                continue


        output_data["CPT_codes"]=CPT_codes

        with open(f"{BASE_DIR}/output_jsons/final_jsons/final_{id_name}.json", "w", encoding="utf-8") as f:
            json.dump(output_data,f,indent=4)

if __name__=="__main__":
    main()