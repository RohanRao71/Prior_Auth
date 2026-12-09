from table_scripts.Cigna import clean_cpt_jsons,code_mapping
from table_scripts import table_extraction
import traceback

def main(payer):
    print("Extracting CPT lists")
    try:
        clean_cpt_jsons.main(payer=payer)
    except:
        print("Failed CPT extraction")
        traceback.print_exc()
        exit()

    print("Creating CPT map.")
    try:
        code_mapping.main(payer=payer)
    except Exception as e:
        print("CPT code map construction failed.")
        traceback.print_exc()
        exit()

    print("Construction of CPT map complete.")