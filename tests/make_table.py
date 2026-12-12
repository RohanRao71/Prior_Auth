import json
import pandas as pd
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[1].as_posix()  # project root

input_path = f"{BASE_DIR}/tests/test_cases.json"

with open(input_path, "r", encoding="utf-8") as f:
    data = json.load(f)

df = pd.read_csv(f"{BASE_DIR}/tests/Policy_Ground_Truth.csv")
cpt_details={}
for item in df["CPT"].unique():
    cpt=str(item.item())
    row = df[df["CPT"]==item].iloc[0]
    payer = row["Payer"]
    policy_id = row["Policy ID"]
    procedure = row["Procedure"]
    cpt_details[str(cpt)]={
        "payer":payer,
        "policy_id":str(policy_id.item()),
        "procedure":procedure
    }

columns = ["case_id","payer","policy_id","cpt","procedure","condition","test_case_type","expected_result","expected_missing_info","expected_exception","notes"]

rows=[]

case_counter=0
for item in data:
    cpt = item[0]
    for case in item[1:]:
        case_counter+=1
        case_id=f"C{case_counter}"
        payer=cpt_details[cpt]["payer"]
        policy_id=cpt_details[cpt]["policy_id"]
        procedure=cpt_details[cpt]["procedure"]
        condition=case["patient"]["diagnosis/condition"]
        test_case_type=case["test_case_type"]
        expected_result=case["expected_overall_result"]
        expected_missing_info=case["expected_missing_info"]
        expected_exception=case["expected_exception"]
        notes=case["notes"]
        rows.append([case_id,payer,policy_id,cpt,procedure,condition,test_case_type,expected_result,expected_missing_info,expected_exception,notes])
print(len(rows))

df_final = pd.DataFrame(data=rows,columns=columns)

df_final.to_csv(f"{BASE_DIR}/tests/Synthetic_Test_Cases.csv")

criteria_details={}

for item in df["CPT"].unique():
    cpt=str(item.item())
    curr_rows = df[df["CPT"]==item].iloc[:]
    criteria_ids=[id for id in curr_rows["Criterion ID"]]
    criteria=[criterion for criterion in curr_rows["Medical Necessity Criterion"]]
    criterion_logic=[logic for logic in curr_rows["Logic (AND/OR)"]]
    criterion_thresholds=[threshold for threshold in curr_rows["Threshold"]]
    criterion_sections=[section for section in curr_rows["Section"]]
    criterion_conditions=[condition for condition in curr_rows["Condition/Indication"]]
    criteria_list = [{
        "id":criteria_ids[i],
        "criterion":criteria[i],
        "condition":criterion_conditions[i],
        "logic":criterion_logic[i],
        "threshold":criterion_thresholds[i],
        "section":criterion_sections[i]} for i in range(len(criteria))]
    criteria_details[cpt]=criteria_list
#print(criterion_details)

#Criterion level table
criteria_columns = ["case_id","case_condition","policy","criterion_id","criterion","criterion_condition","logic","threshold","section","expected_result","patient_evidence","notes"]

criteria_rows=[]

case_counter=1

for item in data:
    
    cpt = item[0]
    for case in item[1:]:
        case_id=f"C{case_counter}"
        case_counter+=1
        curr_criteria = criteria_details[cpt]
        case_condition=case["patient"]["diagnosis/condition"]
        expected_result=""
        patient_evidence=""
        notes = case["notes"]
        for crit in curr_criteria:
            logic = crit["logic"]
            threshold=crit["threshold"]
            section = crit["section"]
            criterion_condition=crit["condition"]
            criterion_name=crit["criterion"]
            criterion_id=crit["id"]
            criteria_rows.append([case_id,case_condition,policy_id,criterion_id,criterion_name,criterion_condition,logic,threshold,section,expected_result,patient_evidence,notes])

df_criteria = pd.DataFrame(data=criteria_rows,columns=criteria_columns)

df_criteria.to_csv(f"{BASE_DIR}/tests/criterion_level_table.csv")

