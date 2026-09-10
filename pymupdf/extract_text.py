import pymupdf
import json
import os

def main():
    #input_path="/home/boston/Projects/PDF_structure/pymupdf/input/Cigna_ACDF.pdf"
    input_path = "/home/boston/Projects/PDF_structure/pymupdf/UHC/input"

    for item in os.listdir(input_path):
        full_path = os.path.join(input_path,item)
        doc_name=item.split(".")[0].split("/")[-1]#.split("Cigna_")[-1]
        

        doc = pymupdf.open(full_path)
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

        with open(f"/home/boston/Projects/PDF_structure/pymupdf/UHC/jsons/{doc_name}.json","w") as file:
            json.dump(final,file,indent=4)
        '''
        with open("/home/boston/Projects/PDF_structure/pymupdf/ACDF.txt","a") as f:
            f.write(text)
            f.write("\n\n\n")'''
