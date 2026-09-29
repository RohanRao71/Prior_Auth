import pandas as pd
from sklearn.metrics import confusion_matrix,ConfusionMatrixDisplay,classification_report
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

df = pd.read_csv("/home/boston/Projects/PDF_structure/tests/csvs/case_level_results.csv")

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
plt.title('Confusion Matrix using Seaborn')
plt.savefig('confusion_matrix.png', dpi=300, bbox_inches='tight')



