import pandas as pd
from sklearn.metrics import confusion_matrix,ConfusionMatrixDisplay,classification_report
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
import os
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[1].as_posix()  # project root


RUN_NO=4

for i in range(RUN_NO):

    curr_run=i+1
    
    print("Current run - ",curr_run)
    dir_path=f"{BASE_DIR}/tests/csv_results/run{curr_run}"
    os.makedirs(dir_path,exist_ok=True)

    df = pd.read_csv(f"{dir_path}/case_level_results.csv")

    ground_truth_col = df.loc[:,"expected_result"]
    predicted_col=df.loc[:,"system_result"]
    ground_truth_list=ground_truth_col.to_list()
    predicted_list=predicted_col.to_list()

    label_mapping={
        "MET":1,
        "NOT MET":2,
        "UNKNOWN":3,
        "CONFLICT/REVIEW":4,
        "NOT APPLICABLE":5
    }

    for item in range(len(ground_truth_list)):
            
        ground_truth_list[item]=label_mapping[ground_truth_list[item]]
        predicted_list[item]=label_mapping[predicted_list[item]]

    class_names = ground_truth_col.unique()

    total=0
    correct=0

    class_report=classification_report(ground_truth_list,predicted_list,target_names=class_names)

    with open(f'{dir_path}/classification_report.txt', 'w', encoding="utf-8") as f:
        f.write(class_report)

    cm = confusion_matrix(ground_truth_list,predicted_list)
    plt.figure(figsize=(6, 5))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                xticklabels=class_names, yticklabels=class_names)


    plt.xlabel('Predicted Labels')
    plt.ylabel('True Labels')
    plt.title('Confusion Matrix')
    plt.savefig(f'{dir_path}/confusion_matrix.png', dpi=300, bbox_inches='tight')

    continue
    #Criteria level metrics

    df_criteria=pd.read_csv(f"{BASE_DIR}/tests/csv_results/run{RUN_NO}/criterion_level_results.csv")
    ground_truth_rows=[]
    for item in df_criteria.loc[:,"ground_truth"]:
        if item == 'NOT APPLICABLE':
            ground_truth_rows.append("UNKNOWN")
        elif item == 'CONFLICT':
            ground_truth_rows.append("CONFLICT/REVIEW")
        else:
            ground_truth_rows.append(item)

    ground_truth_col=pd.Series(ground_truth_rows)
    print(ground_truth_col.unique())
    predicted_col=df_criteria.loc[:,"system_result"]
    ground_truth_list=ground_truth_col.to_list()
    predicted_list=predicted_col.to_list()
    label_mapping={
        "MET":1,
        "NOT MET":2,
        "UNKNOWN":3,
        "CONFLICT/REVIEW":4
    }

    for item in range(len(ground_truth_list)):
        ground_truth_list[item]=label_mapping[ground_truth_list[item]]
        predicted_list[item]=label_mapping[predicted_list[item]]

    class_names = ground_truth_col.unique()
    total=0
    correct=0

    for item in range(len(ground_truth_col)):
        '''if ground_truth_col[item]!="MET" and ground_truth_col[item]!="NOT MET":
            continue'''
        total+=1
        if ground_truth_col[item]==predicted_col[item]:
            correct=correct+1

    print(round(correct*100/total,3))
    print(classification_report(ground_truth_list,predicted_list,target_names=class_names))

    cm = confusion_matrix(ground_truth_list,predicted_list)
    plt.figure(figsize=(6, 5))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                xticklabels=class_names, yticklabels=class_names)


    plt.xlabel('Predicted Labels')
    plt.ylabel('True Labels')
    plt.title('Confusion Matrix')
    plt.savefig(f'{BASE_DIR}/tests/csv_results/run{RUN_NO}/confusion_matrix_criterion.png', dpi=300, bbox_inches='tight')