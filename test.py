import json
import os
from openai import OpenAI
#from pipeline.UHC import llm_reranking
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
provider = "openai"


if provider == "groq":
    llm = ChatGroq(
        api_key=groq_api_key,model=groq_model
    )
elif provider=="openai":
    llm = ChatOpenAI(
        api_key=openai_api_key, model = openai_model
    )

input_path = "/home/boston/Projects/PDF_structure/tests/jsons/test_cases.json"
with open(input_path,"r") as f:
    test_data = json.load(f)

output_path_md = "/home/boston/Projects/PDF_structure/tests/output.md"
output_path_json="/home/boston/Projects/PDF_structure/tests/jsons/output.json"
'''with open(output_path_json,"w") as f:
    json.dump([],f)'''

for cpt in test_data:
    cpt_code=cpt[0]
    print(cpt_code)
    for test_case in cpt[1:]:
        case_id = test_case.get("case_id")
        payer = "Cigna"
        condition=test_case.get("patient").get("diagnosis/condition")

        input_details = {
            "cpt":cpt_code,
            "payer":"Cigna",
            "condition":condition,
            "patient_data":test_case.get("patient")
        }
        input_details["patient_data"]["notes"] = test_case.get("notes")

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

            reranking_output = llm_reranking.answer(input_details=input_details)
            context=reranking_output.get("context")
            cpt_data=reranking_output.get("cpt_data")
            updated_input_details=reranking_output.get("input_details")

            final_answer = answer.main(input_details=updated_input_details,cpt_data=cpt_data,context=context)

            with open(output_path_md, "a") as f:
                f.write(final_answer)
                f.write("\n\n")

        elif payer =="Cigna":

            final_answer=find_policy.main(input_details)

            if final_answer:
                with open(output_path_md, "a") as f:
                    f.write(final_answer["output_message"])
                    f.write("\n\n")
                output_dict = json.loads(final_answer["output_message"])
                output_dict["case_id"]=case_id
                with open(output_path_json,"r") as f:
                    output_list=json.load(f)
                output_list.append(output_dict)
                with open(output_path_json,"w") as f:
                    json.dump(output_list,f,indent=4)
        
        elif payer=="q":
            print("Exiting")
            break
        else:
            print("Invalid payer name")
            break

