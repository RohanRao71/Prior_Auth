import json
import os
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[1].as_posix()  # project root


def main(payer):
    input_path=f"{BASE_DIR}/workflow/{payer}/jsons"
    os.makedirs(input_path,exist_ok=True)

    for item in os.listdir(input_path):
        full_path = os.path.join(input_path,item)
        with open(full_path, "r", encoding="utf-8") as f:
            data = json.load(f)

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
        #data["map"]=blocks_dict
    # print(sections)
        data["sections"]=new_sections
        with open(full_path, "w", encoding="utf-8") as f:
            data = json.dump(data,f,indent=4)