import json
import os
import pandas as pd
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[1].as_posix()  # project root

input_path_results = f"{BASE_DIR}/tests/jsons/output.json"
input_path_cases=f"{BASE_DIR}/tests/jsons/test_cases.json"

RUN_NO=4
RANGE="62*(RUN_NO-1):(62*RUN_NO)-1"
dir_path=f"{BASE_DIR}/tests/csv_results/run{RUN_NO}"
os.makedirs(dir_path,exist_ok=True)

with open(input_path_results, "r", encoding="utf-8") as f:
    results=json.load(f)

with open(input_path_cases, "r", encoding="utf-8") as f:
    test_cases=json.load(f)

test_case_lookup={tc.get("case_id"): tc for i in test_cases for tc in i[1:]}

columns = ["case_id","payer","cpt","condition","test_case_type","expected_result","system_result"]
rows=[]
for result in results[184:]:
    case_id = result.get("case_id")
    test_case_data=test_case_lookup.get(case_id)
    payer="Cigna"
    cpt=result.get("Query").get("CPT")
    condition=result.get("Query").get("Condition")
    if test_case_data:
        test_case_type=test_case_data.get("test_case_type")
        expected_result=test_case_data.get("expected_overall_result")
    else:
        test_case_type=None
        expected_result=None
    system_result = result.get("final_result")
    rows.append([case_id,payer,cpt,condition,test_case_type,expected_result,system_result])

df = pd.DataFrame(data=rows,columns=columns)

df.to_csv(f"{BASE_DIR}/tests/csv_results/run{RUN_NO}/case_level_results.csv")

criterion_rows=[]
criterion_columns = ["case_id","criterion_id","criterion","ground_truth","system_result","evidence","policy_citation","notes"]

for result in results[184:]:
    case_id = result.get("case_id")
    policy_name = result.get("Policy Name")
    print(case_id)
    for criterion in result.get("Medical Necessity Criteria"):
        criterion_id = criterion.get("Criterion ID")
        criterion_name=criterion.get("Criterion")
        ground_truth=None
        system_criterion_result=criterion.get("result").get("MET")
        if system_criterion_result=="YES":
            system_criterion_result="MET"
        elif system_criterion_result=="NO":
            system_criterion_result="NOT MET"
        evidence = criterion.get("result").get("supporting_patient_evidence")
        
        reason=criterion.get("result").get("Reason")

        criterion_rows.append([case_id,criterion_id,criterion_name,ground_truth,system_criterion_result,evidence,policy_name,reason])
    
df_criterion=pd.DataFrame(data=criterion_rows,columns=criterion_columns)

df_criterion.to_csv(f"{BASE_DIR}/tests/csv_results/run{RUN_NO}/criterion_level_results.csv")
        
