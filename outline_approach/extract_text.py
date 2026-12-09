import pymupdf
import json
import os

def main(input_path,payer):
    
    json_path=f"/home/boston/Projects/PDF_structure/workflow/{payer}/jsons"
    os.makedirs(json_path,exist_ok=True)

    doc_name=input_path.split(".")[0].split("/")[-1]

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

    with open(f"{json_path}/{doc_name}.json","w") as file:
        json.dump(final,file,indent=4)
    '''
    with open("/home/boston/Projects/PDF_structure/pymupdf/ACDF.txt","a") as f:
        f.write(text)
        f.write("\n\n\n")'''
