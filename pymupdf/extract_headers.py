import pymupdf
import json
import os
#input_path="/home/boston/Projects/PDF_structure/pymupdf/input/Cigna_ACDF.pdf"


def main():
    input_path = "/home/boston/Projects/PDF_structure/pymupdf/UHC/input"

    for item in os.listdir(input_path):
        full_path = os.path.join(input_path,item)

        doc_name=item.split(".")[0].split("/")[-1]#.split("Cigna_")[-1]
        print(doc_name)
        doc = pymupdf.open(full_path)

        # Retrieve the document's Table of Contents (bookmarks)
        toc = doc.get_toc()

        counter=0
        sections=[]
        
        with open(f"/home/boston/Projects/PDF_structure/pymupdf/UHC/jsons/{doc_name}.json","r") as f:
            data=json.load(f)
        

        with open(f"/home/boston/Projects/PDF_structure/pymupdf/UHC/output/{doc_name}.txt","w") as f:

            for t in toc:
                level = t[0]   # 1 = H1, 2 = H2, 3 = H3, etc.
                title = t[1]   # The actual text of the heading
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
                #print(f"{"  "*(level)} {title} -> page {page_num}")

        data["sections"]=sections
        with open(f"/home/boston/Projects/PDF_structure/pymupdf/UHC/jsons/{doc_name}.json","w") as file:
            json.dump(data,file,indent=4)