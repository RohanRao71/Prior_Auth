import json
import os
from openai import OpenAI
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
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
    
    input_details["documents_list"]=find_policy.load_documents_list(payer)

    final_answer=find_policy.main(input_details)
    if final_answer:
            os.makedirs(f"{BASE_DIR}/output",exist_ok=True)
            with open(f"{BASE_DIR}/output/output.md", "a", encoding="utf-8") as f:
                f.write(final_answer["output_message"])
                f.write("\n\n")

    