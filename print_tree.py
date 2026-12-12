import json
import os
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[0].as_posix()  # project root


def print_tree(section_lookup,parent_id=None, prefix="", file=None,concise=False):
    
    if concise:
        children_list = [
            section
            for section in children.get(parent_id, [])
            if section["visible"] #and parent_id and section["title"]!= section_lookup[parent_id]["title"]
        ]
    else:
        children_list = [
            section
            for section in children.get(parent_id, [])
           # if parent_id and section["title"]!= section_lookup[parent_id]["title"]
        ]

    for i, section in enumerate(children_list):

        if section['title'][0].isdigit():
            continue
        is_last = i == len(children_list) - 1

        connector = "└── " if is_last else "├── "

        print(
            prefix + connector +
            f"{section['id']} | {section['title']}",
            file=file
        )

        child_prefix = prefix + ("    " if is_last else "│   ")

        print_tree(
            section_lookup,
            parent_id=section["id"],
            prefix=child_prefix,
            file=file,
            concise=concise
        )


input_path = f"{BASE_DIR}/output_jsons/mapped_sections"
output_path = f"{BASE_DIR}/output_trees"

payer_companies=["UHC","Cigna"]
path = f"{BASE_DIR}/pipeline"
output_paths=[f"{path}/{i}/output_trees" for i in payer_companies]
input_paths=[f"{path}/{i}/output_jsons/merged_jsons" for i in payer_companies]

for id in range(len(input_paths)):
    input_path=input_paths[id]
    output_path=output_paths[id]
    #print(output_path)
    os.makedirs(output_path, exist_ok=True)


    for item in os.listdir(input_path):

        if not item.endswith(".json"):
            continue

        full_path = os.path.join(input_path, item)

        id_name = item.removeprefix("merged_").removesuffix(".json")

        with open(full_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        sections = data["sections"]

        section_lookup = {section["id"]:section for section in sections}

        # parent_id -> children
        children = {}

        for section in sections:

            parent_id = section["parent_id"]

            if parent_id not in children:
                children[parent_id] = []

            children[parent_id].append(section)

        output_file = os.path.join(
            output_path,
            f"tree_{id_name}.txt"
        )
        #print(output_file)
        if len(sections)>150 and len(sections)<500:
            for section in sections:
                if section["level"]>3:
                    section["visible"]=False
            print(id_name,"- concise",)
            with open(output_file, "w", encoding="utf-8") as f:
                print_tree(section_lookup,file=f,concise=True)

        elif len(sections)>500:
            print(id_name,"- concise",)
            for section in sections:
                if section["level"]>2:
                    section["visible"]=False
            with open(output_file, "w", encoding="utf-8") as f:
                print_tree(section_lookup,file=f,concise=True)
        else:
            print(id_name,"- not concise",)
            with open(output_file, "w", encoding="utf-8") as f:
                print_tree(section_lookup,file=f,concise=False)