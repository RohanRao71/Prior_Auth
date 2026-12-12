import pymupdf
import json
import os
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[1].as_posix()  # project root

def main(input_path,payer):

    
    output_tree_path=f"{BASE_DIR}/workflow/{payer}/output"
    os.makedirs(output_tree_path,exist_ok=True)
    json_path=f"{BASE_DIR}/workflow/{payer}/jsons"
    os.makedirs(json_path,exist_ok=True)

    doc_name=Path(input_path).name.split(".")[0]
    print(doc_name)
    doc = pymupdf.open(input_path)

    toc = doc.get_toc()

    counter=0
    sections=[]
    
    with open(f"{json_path}/{doc_name}.json", "r", encoding="utf-8") as f:
        data=json.load(f)
    

    with open(f"{output_tree_path}/{doc_name}.txt", "w", encoding="utf-8") as f:

        for t in toc:
            level = t[0]  
            title = t[1]   
            page_num = t[2]
            visible=True
            if level>2:
                visible=False
            counter=counter+1
            output={
                "id":f"S{counter}",
                "title":title,
                "level":level,
                "page":page_num,
                "visible":visible
            }
            sections.append(output)
            if visible:
                f.write(f"{"  "*(level)}S{counter} | {title} -> page {page_num}")
                f.write("\n")

    data["sections"]=sections

    with open(f"{json_path}/{doc_name}.json", "w", encoding="utf-8") as file:
        json.dump(data,file,indent=4)