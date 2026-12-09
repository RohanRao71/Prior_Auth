import json
import os
from openai import OpenAI
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
import find_policy
from pathlib import Path

api_key = os.getenv("OPENAI_API_KEY")
openai_model = os.getenv("OPENAI_MODEL")
groq_model=os.getenv("GROQ_MODEL")
groq_api_key=os.getenv("GROQ_API_KEY")
openai_api_key = os.getenv("OPENAI_API_KEY")
provider = "groq"


if provider == "groq":
    llm = ChatGroq(
        api_key=groq_api_key,model=groq_model
    )
elif provider=="openai":
    llm = ChatOpenAI(
        api_key=openai_api_key, model = openai_model
    )

payers = ["UHC","Cigna"]

while True:

    payer = input("Enter payer (UHC or Cigna): ")
    if payer=="q":
        exit()
    if payer not in payers:
        print("Not a valid payer. Please enter one of Cigna or UHC")
        continue
    cpt=input("Enter cpt code: ")
    condition=input("Enter condition: ")
    input_details = {
            "Payer":payer,
            "CPT":cpt,
            "Condition":condition
        }
    
    is_doc_list = False
    doc_tree_path = f"/home/boston/Projects/PDF_structure/workflow/{payer}/doc_list/procedure_directory"
    dir_path = Path(doc_tree_path)
    if dir_path.is_dir():
        doc_data_path=f"/home/boston/Projects/PDF_structure/workflow/{payer}/doc_list/json"
        if dir_path.is_dir():
            is_doc_list=True

    if is_doc_list:
        for item in os.listdir(doc_tree_path):
            curr_path = os.path.join(doc_tree_path,item)
            with open(curr_path,"r") as f:
                doc_tree=f.read()
        for item in os.listdir(doc_data_path):
            curr_path = os.path.join(doc_data_path,item)
            with open(curr_path,"r") as f:
                doc_data=json.load(f)
        input_details["documents_list"]={
            "exists":True,
            "tree":doc_tree,
            "data":doc_data}
    else:
        input_details["documents_list"]={"exists":False}
    
    final_answer=find_policy.main(input_details)
    if final_answer:
            with open("/home/boston/Projects/PDF_structure/output/output.md", "a") as f:
                f.write(final_answer["output_message"])
                f.write("\n\n")

    