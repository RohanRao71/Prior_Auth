import pandas as pd
import json

with open("/home/boston/Projects/PDF_structure/table_scripts/extracted_table.json","r") as f:
    data=json.load(f)
print(type(data))
print(len(data))

columns=[]

for item in data[0]:
    columns.append(data[0][item].strip(" ").replace("\u00ae","").replace("\n",""))

output=[]
for curr in data[0:]:
    vals=list(curr.values())
    new_vals=[i.strip(" ").replace("\u00ae","").replace("\n","") for i in vals]
    if new_vals==columns:
        continue
    temp_dict=dict(zip(columns,new_vals))
    output.append(temp_dict)

final_output={item["CPT Code"]:item for item in output}
print(output[:3])


with open("/home/boston/Projects/PDF_structure/table_scripts/Master_table.json","w") as f:
    json.dump(final_output,f,indent = 4)

#for item in data:



'''df = pd.read_csv("/home/boston/Projects/PDF_structure/table_scripts/extracted_table.csv")

df.columns=df.iloc[0,:]
print(df.columns)
print(df.head(3))'''

