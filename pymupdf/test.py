import pymupdf4llm
import pymupdf
input_path="/home/boston/Projects/PDF_structure/pypdf/Cigna_ACDF.pdf"
'''md_text = pymupdf4llm.to_markdown(input_path)
with open("/home/boston/Projects/PDF_structure/pymupdf/output.md","w") as f:
    f.write(md_text)'''

doc = pymupdf.open(input_path)
print(doc.metadata)
