import json
import os
from openai import OpenAI
from pipeline.UHC import llm_reranking
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from UHC import answer
import find_policy
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[0].as_posix()  # project root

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
    if payer=="q":
        exit()
    cpt=input("Enter cpt code: ")
    condition=input("Enter condition: ")
    input_details = {
            "Payer":payer,
            "CPT":cpt,
            "Condition":condition
        }
    
    os.makedirs(f"{BASE_DIR}/output",exist_ok=True)
    if payer == "UHC":
        doc_tree_path = f"{BASE_DIR}/workflow/UHC/doc_list/procedure_directory/Medical-Record-Requirements-for-Pre-Service.txt"
        doc_data_path=f"{BASE_DIR}/workflow/UHC/doc_list/json/Medical-Record-Requirements-for-Pre-Service.json"

        cpt_map_path=f"{BASE_DIR}/table_scripts/UHC/policy_docs/CPT_map.json"

        with open(cpt_map_path, "r", encoding="utf-8") as f:
            cpt_map = json.load(f)

        with open(doc_tree_path, "r", encoding="utf-8") as f:
            doc_tree=f.read()

        with open(doc_data_path, "r", encoding="utf-8") as f:
            doc_data=json.load(f)

        reranking_output = llm_reranking.answer(input_details=input_details)
        context=reranking_output.get("context")
        cpt_data=reranking_output.get("cpt_data")
        updated_input_details=reranking_output.get("input_details")

        final_answer = answer.main(input_details=updated_input_details,cpt_data=cpt_data,context=context)

        with open(f"{BASE_DIR}/output/output.md", "a", encoding="utf-8") as f:
            f.write(final_answer)

    elif payer =="Cigna":

        final_answer=find_policy.main(input_details)

        if final_answer:
            with open(f"{BASE_DIR}/output/output.md", "a", encoding="utf-8") as f:
                f.write(final_answer["output_message"])
                f.write("\n\n")

    elif payer=="q":
        print("Exiting")
        break
    else:
        print("Invalid payer name")
        break


