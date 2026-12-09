import pymupdf
import json
import os

def main(input_path,payer):

    
    output_tree_path=f"/home/boston/Projects/PDF_structure/workflow/{payer}/output"
    os.makedirs(output_tree_path,exist_ok=True)
    json_path=f"/home/boston/Projects/PDF_structure/workflow/{payer}/jsons"
    os.makedirs(json_path,exist_ok=True)

    doc_name=input_path.split(".")[0].split("/")[-1]
    print(doc_name)
    doc = pymupdf.open(input_path)

    toc = doc.get_toc()

    counter=0
    sections=[]
    
    with open(f"{json_path}/{doc_name}.json","r") as f:
        data=json.load(f)
    

    with open(f"{output_tree_path}/{doc_name}.txt","w") as f:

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

    with open(f"{json_path}/{doc_name}.json","w") as file:
        json.dump(data,file,indent=4)