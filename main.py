import json
import os
from openai import OpenAI
from pipeline.UHC import llm_reranking
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from UHC import answer
import find_policy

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


while True:

    payer = input("Enter payer (UHC or Cigna): ")

    if payer == "UHC":
        doc_tree_path = "/home/boston/Projects/PDF_structure/UHC/procedure_directory/Documentation_requirements_UHC.txt"
        doc_data_path="/home/boston/Projects/PDF_structure/UHC/output_table_json/Documentation_requirements_UHC.json"

        cpt_map_path="/home/boston/Projects/PDF_structure/CPT_table_scripts/UHC/policy_docs/CPT_map.json"

        with open(cpt_map_path,"r") as f:
            cpt_map = json.load(f)

        with open(doc_tree_path,"r") as f:
            doc_tree=f.read()

        with open(doc_data_path,"r") as f:
            doc_data=json.load(f)

        cpt=input("Enter cpt code: ")
        cpt_data=cpt_map.get(cpt,None)
        procedure = cpt_data.get("Description",None)
        policy = cpt_data.get("source",None)

        query = input(f"Ask a question about the procedure {procedure}: ")

        context = llm_reranking.answer(query,procedure,policy)

        final_answer = answer.main(question=query,cpt_data=cpt_data,context=context)

        with open("/home/boston/Projects/PDF_structure/output/output.md", "a") as f:
            f.write(final_answer)

    elif payer =="Cigna":
        cpt = input("Enter a cpt code: ")
        final_answer=find_policy.main(cpt)

        if final_answer:
            with open("/home/boston/Projects/PDF_structure/output/output.md", "a") as f:
                f.write(final_answer)
                f.write("\n\n")

    elif payer=="q":
        print("Exiting")
        break
    else:
        print("Invalid payer name")
        break


