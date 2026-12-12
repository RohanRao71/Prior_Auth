import os
from outline_approach import process_input
from table_scripts.Cigna import process_cpts,create_master_table
from table_scripts.UHC.policy_docs import extract_cpts
from table_scripts.UHC import extract_table,process_table
from table_scripts import table_extraction
from UHC import create_table
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[0].as_posix()  # project root

payers=["Cigna","UHC"]

input_path=f"{BASE_DIR}/input_docs"

for payer in payers:
    os.makedirs(f"{input_path}/{payer}",exist_ok=True)

for directory in os.listdir(input_path):
    full_path=os.path.join(input_path,directory)
    policy_docs_path = f"{full_path}/policy_docs"
    master_table_path=f"{full_path}/master_table"
    doc_list_path = f"{full_path}/documentation_list"
    os.makedirs(policy_docs_path,exist_ok=True)
    os.makedirs(master_table_path,exist_ok=True)
    os.makedirs(doc_list_path,exist_ok=True)    
    curr_payer=directory
    if directory == "Cigna":
        print("Processing Cigna docs\n")
        table_path=f"{full_path}/master_table"
        for item in os.listdir(table_path):
            curr_path=os.path.join(table_path,item)
            table_extraction.main(input_path=curr_path,payer=curr_payer,is_master_table=True)
            create_master_table.main(payer=curr_payer)

        for item in os.listdir(f"{full_path}/policy_docs"):
            curr_path = os.path.join(f"{full_path}/policy_docs",item)
            print("Processing ",curr_path)
            process_input.main(input_path=curr_path,payer=curr_payer)
            table_extraction.main(input_path=curr_path,payer=curr_payer,is_master_table=False)
        process_cpts.main(payer=curr_payer)
        print("\n")

    elif directory == "UHC":
        print("Processing UHC docs\n")
        for item in os.listdir(master_table_path):
            curr_path=os.path.join(master_table_path,item)
            extract_table.main(payer=curr_payer,input_path=curr_path)
            process_table.main(payer=curr_payer)
        for item in os.listdir(doc_list_path):
            curr_path=os.path.join(doc_list_path,item)
            table_extraction.main(input_path=curr_path,payer=curr_payer,is_master_table=False)
            create_table.main(payer=curr_payer)
        for item in os.listdir(policy_docs_path):
            curr_path=os.path.join(policy_docs_path,item)
            print("Processing ",curr_path)
            process_input.main(input_path=curr_path,payer=curr_payer)
            table_extraction.main(input_path=curr_path,payer=curr_payer,is_master_table=False)
        extract_cpts.main(payer=payer)
        print("\n")