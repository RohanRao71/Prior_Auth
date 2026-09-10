import json
import os
import traceback
from test_inference import answer_question

docling_approach=True

if docling_approach:
    tree_path="/home/boston/Projects/PDF_structure/pipeline/Cigna/output_trees/tree_"
    json_data_path="/home/boston/Projects/PDF_structure/pipeline/Cigna/output_jsons/merged_jsons/merged_"
else:
    tree_path="/home/boston/Projects/PDF_structure/pymupdf/Cigna/output/"
    json_data_path="/home/boston/Projects/PDF_structure/pymupdf/Cigna/jsons/"

with open("/home/boston/Projects/PDF_structure/CPT_table_scripts/Cigna/Master_table.json","r") as f1:
    table_data = json.load(f1)

with open ("/home/boston/Projects/PDF_structure/CPT_table_scripts/Cigna/CPT_map.json","r") as f2:
    policy_map=json.load(f2)



question=" "

while True:
    
    question = input("Enter the CPT code: ")
    if question=="q":
        break
    try:
        retrieved_policies = policy_map[question]
        if len(retrieved_policies)>1:
            policies = retrieved_policies[1:]
        else: policies=retrieved_policies
        for i in range(len(policies)):
            if len(policies[i].split(" "))>1:
                new_name = "_".join(policies[i].split(" "))
                policies[i]=new_name
        tree_file_paths=[f"{tree_path}{policy}.txt" for policy in policies]

        tree_file_path = tree_file_paths[0]
        print(tree_file_path)
        data_file_paths=[f"{json_data_path}{policy}.json" for policy in policies]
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
            continue

        if question[0]=="+":
            question=question[1:]
        try:
            cpt_data = table_data[question]
            procedure_name = table_data[question]["CPT Code Description"]
        except:
            print("The CPT code was not found in the master table.")
            continue

        answer_question(structure_tree,cpt_data,blocks,sections,policy_name)
            #print(structure_tree)

    except Exception as error:
        print(error)
        traceback.print_exc()

