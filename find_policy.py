import json
import os
import traceback
from test_inference import answer_question
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[0].as_posix()  # project root

docling_approach=False

if docling_approach:
    tree_path=f"{BASE_DIR}/pipeline/Cigna/output_trees/tree_"
    json_data_path=f"{BASE_DIR}/pipeline/Cigna/output_jsons/merged_jsons/merged_"
else:
    tree_path=f"{BASE_DIR}/outline_approach/Cigna/output/"
    json_data_path=f"{BASE_DIR}/outline_approach/Cigna/jsons/"


KEY_ALIASES = {"payer":"Payer","cpt":"CPT","condition":"Condition"}

def normalize_input_details(input_details):
    """Canonical keys are "Payer", "CPT" and "Condition"; lowercase variants are accepted."""
    for alias,canonical in KEY_ALIASES.items():
        if canonical not in input_details and alias in input_details:
            input_details[canonical]=input_details.pop(alias)
    return input_details


def load_documents_list(payer):
    """Load the payer-level documentation-requirements tree and data, if ingestion produced them."""
    doc_tree_path = Path(BASE_DIR) / "workflow" / payer / "doc_list" / "procedure_directory"
    doc_data_path = Path(BASE_DIR) / "workflow" / payer / "doc_list" / "json"
    if not (doc_tree_path.is_dir() and doc_data_path.is_dir()):
        return {"exists":False}
    doc_tree = None
    doc_data = None
    for item in sorted(doc_tree_path.iterdir()):
        with open(item, "r", encoding="utf-8") as f:
            doc_tree=f.read()
    for item in sorted(doc_data_path.iterdir()):
        with open(item, "r", encoding="utf-8") as f:
            doc_data=json.load(f)
    if doc_tree is None or doc_data is None:
        return {"exists":False}
    return {"exists":True,"tree":doc_tree,"data":doc_data}


def main(input_details):

    input_details = normalize_input_details(input_details)
    payer = input_details.get("Payer")

    tree_path = f"{BASE_DIR}/workflow/{payer}/output"
    json_data_path = f"{BASE_DIR}/workflow/{payer}/jsons"

    try:
        with open(f"{BASE_DIR}/workflow/{payer}/Master_table.json", "r", encoding="utf-8") as f:
            table_data = json.load(f)
    except:
        table_data=None

    try:
        with open(f"{BASE_DIR}/workflow/{payer}/CPT_map.json", "r", encoding="utf-8") as f:
            policy_map=json.load(f)
    except:
        print("No policy map found")
        policy_map=None

    if "documents_list" not in input_details:
        input_details["documents_list"]=load_documents_list(payer)

    cpt=input_details.get("CPT")
    if not policy_map or cpt not in policy_map:
        print(f"CPT {cpt} not found in the {payer} CPT map. Run document_ingestion.py first.")
        return None
    procedure = policy_map.get(cpt).get("procedure")
    try:
        retrieved_policies = policy_map.get(cpt).get("programs")
        if retrieved_policies:
            if len(retrieved_policies)>1:
                policies = retrieved_policies[1:]
            else: policies=retrieved_policies
            for i in range(len(policies)):
                if len(policies[i].split(" "))>1:
                    new_name = "_".join(policies[i].split(" "))
                    policies[i]=new_name
            tree_file_paths=[f"{tree_path}/{policy}.txt" for policy in policies]

            tree_file_path = tree_file_paths[0]
            print(tree_file_path)
            data_file_paths=[f"{json_data_path}/{policy}.json" for policy in policies]
            data_file_path=data_file_paths[0]
            print(data_file_path)
            if docling_approach:
                policy_name = Path(data_file_path).name.split(".")[0].split("merged_")[-1]
            else:
                policy_name = Path(data_file_path).name.split(".")[0]

            try:
                with open(tree_file_path, "r", encoding="utf-8") as tree_file:
                    structure_tree = tree_file.read()
                with open(data_file_path, "r", encoding="utf-8") as data_file:
                    data = json.load(data_file)
                blocks = data ["blocks"]
                sections= data ["sections"]
            except:
                print("The policy documents for the given procedure are not available yet.")
                traceback.print_exc()
                return None

        if cpt[0]=="+":
            cpt=cpt[1:]
        try:
            if table_data:
                cpt_data = table_data.get(cpt,None)
                if not cpt_data:
                        cpt_data=policy_map.get(cpt,None)
                        if cpt_data:
                            print(f"Prior Authorization details not found for the CPT code. The relevant policy is {policy_name}")
                            new_cpt_data={
                                "program":policy_name,
                                "cpt":cpt_data["cpt"],
                                "procedure":cpt_data["procedure"],
                                "pa_requirement":"Unsure"
                            }
                        else:
                            print("Not enough details about the given CPT in the system.")
                            return None
                else:
                    new_cpt_data=cpt_data
            else:
                new_cpt_data={
                                "program":policy_name,
                                "cpt":cpt,
                                "procedure":procedure,
                                "pa_requirement":"Unsure"
                            }
        except:
            print("The CPT code was not found in the master table.")
            traceback.print_exc()
            return None

        final_answer = answer_question(input_details,structure_tree,new_cpt_data,blocks,sections,policy_name)

        return {
            "policy":policy_name,
            "output_message":final_answer["output_message"]
        }
    except Exception as error:
        print(error)
        traceback.print_exc()


