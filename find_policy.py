import json
import os
import traceback
from test_inference import answer_question

docling_approach=False

if docling_approach:
    tree_path="/home/boston/Projects/PDF_structure/pipeline/Cigna/output_trees/tree_"
    json_data_path="/home/boston/Projects/PDF_structure/pipeline/Cigna/output_jsons/merged_jsons/merged_"
else:
    tree_path="/home/boston/Projects/PDF_structure/outline_approach/Cigna/output/"
    json_data_path="/home/boston/Projects/PDF_structure/outline_approach/Cigna/jsons/"


def main(input_details):
    
    payer = input_details.get("Payer")

    tree_path = f"/home/boston/Projects/PDF_structure/workflow/{payer}/output"
    json_data_path = f"/home/boston/Projects/PDF_structure/workflow/{payer}/jsons"

    try:
        with open(f"/home/boston/Projects/PDF_structure/workflow/{payer}/Master_table.json","r") as f:
            table_data = json.load(f)
    except:
        table_data=None

    try:
        with open (f"/home/boston/Projects/PDF_structure/workflow/{payer}/CPT_map.json","r") as f:
            policy_map=json.load(f)
    except:
        print("No policy map found")
        policy_map=None

    cpt=input_details.get("CPT")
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
                policy_name = data_file_path.split(".")[0].split("merged_")[-1]
            else:
                policy_name = data_file_path.split(".")[0].split("/")[-1]

            try:
                with open(tree_file_path,"r") as tree_file:
                    structure_tree = tree_file.read()
                with open(data_file_path,"r") as data_file:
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


