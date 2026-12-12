import pymupdf
import json
import os
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[1].as_posix()  # project root

def main(input_path,payer):
    
    json_path=f"{BASE_DIR}/workflow/{payer}/jsons"
    os.makedirs(json_path,exist_ok=True)

    doc_name=Path(input_path).name.split(".")[0]

    doc = pymupdf.open(input_path)
    print(doc_name)

    blocks=[]

    total_pages=doc.page_count

    counter=0

    for page in range(total_pages):
        output={}
        curr_page = doc[page]
        text = curr_page.get_text("blocks") 

        for block in text:    
            counter=counter+1
            bbox=[coord for coord in block[0:4]]
            output={
                "id":f"b{counter}",
                "page":page+1,
                "content":block[4],
                "bbox":bbox
            }
            blocks.append(output)

    final={"document":{"filename":doc_name},"blocks":blocks} 

    with open(f"{json_path}/{doc_name}.json", "w", encoding="utf-8") as file:
        json.dump(final,file,indent=4)
    '''
    with open(f"{BASE_DIR}/pymupdf/ACDF.txt", "a", encoding="utf-8") as f:
        f.write(text)
        f.write("\n\n\n")'''
