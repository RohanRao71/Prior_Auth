import json
import os
from openai import OpenAI
#from pipeline.UHC import llm_reranking
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from UHC import answer
import find_policy
import pymupdf
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[0].as_posix()  # project root

api_key = os.getenv("OPENAI_API_KEY")
openai_model = os.getenv("OPENAI_MODEL")
groq_model=os.getenv("GROQ_MODEL")
groq_api_key=os.getenv("GROQ_API_KEY")
openai_api_key = os.getenv("OPENAI_API_KEY")
provider = "openai"


if provider == "groq":
    llm = ChatGroq(
        api_key=groq_api_key,model=groq_model
    )
elif provider=="openai":
    llm = ChatOpenAI(
        api_key=openai_api_key, model = openai_model
    )

input_path = f"{BASE_DIR}/tests/jsons/test_cases.json"
with open(input_path, "r", encoding="utf-8") as f:
    test_data = json.load(f)

output_path_md = f"{BASE_DIR}/tests/output.md"
output_path_json=f"{BASE_DIR}/tests/jsons/output_latest.json"
os.makedirs(f"{BASE_DIR}/tests/jsons",exist_ok=True)
with open(output_path_json, "w", encoding="utf-8") as f:
    json.dump([],f)
synthetic_docs_path=f"{BASE_DIR}/tests/synthetic_docs"
cases=[]
synthetic_guide={}
for item in os.listdir(synthetic_docs_path):
    full_path = os.path.join(synthetic_docs_path,item)
    doc=pymupdf.open(full_path)
    doc_content=""
    for page in doc:
        text=page.get_text()
        doc_content+="\n"
        doc_content+=text
        doc_content+="\n"
    if item[2]=="_":
        case_id = item[:2]
    else:
        case_id=item[:3]
    if case_id not in cases:
        cases.append(case_id)
        synthetic_guide[case_id]=doc_content
    else:
        synthetic_guide[case_id]+="\n"
        synthetic_guide[case_id]+=doc_content
        synthetic_guide[case_id]+="\n"

with open(f"{BASE_DIR}/tests/documentation_lookup.json", "w", encoding="utf-8") as f:
    json.dump(synthetic_guide,f,indent=4)

for cpt in test_data:
    cpt_code=cpt[0]
    print(cpt_code)
    for test_case in cpt[1:]:
        case_id = test_case.get("case_id")
        if not synthetic_guide.get(case_id):
            print("Docs not found")
            continue
        print(case_id)
        patient_documentation=synthetic_guide.get(case_id)
        payer = "Cigna"
        condition=test_case.get("patient").get("diagnosis/condition")
        patient_data=test_case.get("patient")
        input_details = {
            "CPT":cpt_code,
            "Payer":payer,
            "Condition":condition,
            "patient_data":patient_data,
            "patient_documentation":patient_documentation,
            "documents_list":find_policy.load_documents_list(payer)
        }
        input_details["patient_data"]["notes"] = test_case.get("notes")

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

            with open(output_path_md, "a", encoding="utf-8") as f:
                f.write(final_answer)
                f.write("\n\n")

        elif payer =="Cigna":

            final_answer=find_policy.main(input_details)

            if final_answer:
                with open(output_path_md, "a", encoding="utf-8") as f:
                    f.write(final_answer["output_message"])
                    f.write("\n\n")
                output_dict = json.loads(final_answer["output_message"])
                output_dict["case_id"]=case_id
                with open(output_path_json, "r", encoding="utf-8") as f:
                    output_list=json.load(f)
                output_list.append(output_dict)
                with open(output_path_json, "w", encoding="utf-8") as f:
                    json.dump(output_list,f,indent=4)
        
        elif payer=="q":
            print("Exiting")
            break
        else:
            print("Invalid payer name")
            break

