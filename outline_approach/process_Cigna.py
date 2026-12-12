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

    full_path = f"{json_path}/{doc_name}.json"

    doc = pymupdf.open(input_path)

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

    toc = doc.get_toc()

    counter=0
    sections=[]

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

    final["sections"]=sections
    data = final

    doc_name = data.get("document").get("filename")
    blocks=data["blocks"]
    sections=data["sections"]
    page_lookup={section["page"]:section["id"] for section in sections if section["visible"]}
    page_boundaries = [section["page"] for section in sections
                    if section["visible"]]
    #print(page_boundaries)

    section_lookup = {section["id"] : section for section in sections}
    for item in section_lookup:
        section_lookup[item]["child_blocks"]=[]
    lpointer=0
    rpointer=1
    n_blocks=[]

    for item in blocks:
        if rpointer==len(page_boundaries):
            break
        if item["page"]<page_boundaries[lpointer]:
            continue
        if item["page"]>=page_boundaries[lpointer] and item["page"]<page_boundaries[rpointer]:
            n_blocks.append(item["id"])
        elif item["page"]==page_boundaries[rpointer]:
            #blocks_dict[f"{page_boundaries[lpointer][0]}-{page_boundaries[rpointer][1]}"]=n_blocks
            curr_id = page_lookup[page_boundaries[lpointer]]
            #print(curr_id," - ",page_boundaries[lpointer][1])
            section_lookup[f"{curr_id}"]["child_blocks"]=n_blocks

            n_blocks=[item["id"]]
            lpointer+=1
            rpointer+=1
    final_page_break=page_boundaries[-1]
    final_id=page_lookup[page_boundaries[-1]]
    final_child_blocks=[]
    for item in blocks:
        if item["page"]<final_page_break:
            continue
        final_child_blocks.append(item["id"])
    section_lookup[final_id]["child_blocks"]=final_child_blocks
    new_sections=[section_lookup[section] for section in section_lookup]

    data["sections"]=new_sections
    with open(full_path, "w", encoding="utf-8") as f:
        json.dump(data,f,indent=4)


