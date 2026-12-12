import json
import os
import re
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[2].as_posix()  # project root

path = f"{BASE_DIR}/pipeline/UHC/output_jsons/merged_jsons"
os.makedirs(f"{BASE_DIR}/pipeline/UHC/output_jsons/chunked_jsons",exist_ok=True)

for item in os.listdir(path):
    full_path = os.path.join(path,item)
    doc_name = Path(full_path).name.split(".")[0].split("merged_")[-1]
    print(doc_name)
    with open(full_path, "r", encoding="utf-8") as f:
        data=json.load(f)

    blocks=data["blocks"]
    sections=data["sections"]
    source = data["document"]["filename"]
    section_lookup = {section["id"]:section for section in sections}
    block_lookup = {block["id"]:block for block in blocks}
    output=[]
    counter=1
    for section_id in section_lookup:
        chunks = []
        section=section_lookup[section_id]
        section_content=""
        #section_content=f"Source policy - {source}"
        #section_content+="\n"
        section_content+=section["path"]
        section_content+="\n"
        section_content+=section["title"]
        section_content+="\n"
        chunk= ""
        section_lookup[section_id]["child_chunks"]=[]
        OVERLAP=300
        MAX_SIZE=3000
        if len(section["child_blocks"])>0:
            content=""
            for block_id in section["child_blocks"]:
                content+=block_lookup[block_id]["text"]
                content+="\n"
            
            sentences = re.split(r'(?<=[.!?])\s+', content)
            
            for sentence in sentences:

                sentence=sentence.strip()
                if not sentence:
                    continue
                if len(chunk+sentence)>MAX_SIZE:
                    if chunk:
                        chunks.append(chunk)
                        overlap = chunk[-OVERLAP:]
                        chunk = overlap + " " + sentence
                    else:
                        chunk = sentence

                else:
                    if chunk:
                        chunk = chunk + " " + sentence
                    else:
                        chunk=sentence
            if chunk:
                chunks.append(chunk)
            
            new_chunks=[]
            for chunk_item in chunks:
                if len(chunk_item)>MAX_SIZE:
                    for i in range(0,len(chunk_item),MAX_SIZE):
                        reduced_chunk=chunk_item[i:i+MAX_SIZE]
                        new_chunks.append(reduced_chunk)
                else:
                    new_chunks.append(chunk_item)

            for chunk_item in new_chunks:
                section_lookup[section_id]["child_chunks"].append(f"C{counter}")

                temp = {
                    "id":f"C{counter}",
                    "parent_section_id":section_id,
                    "path":section["path"],
                    "content":section_content+chunk_item
                }

                counter=counter+1
                output.append(temp)
                
        else:
            continue

    print(len(output))
    output_path = f"{BASE_DIR}/pipeline/UHC/output_jsons/chunked_jsons/chunked_{doc_name}.json"
    new_sections = [section_lookup[section_id] for section_id in section_lookup]
    data["chunks"]=output
    data["sections"] = new_sections
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(data,f,indent=4)
                
                    