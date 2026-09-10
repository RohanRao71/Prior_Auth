import camelot
import os
import pandas as pd
import json
input_path = "/home/boston/Projects/PDF_structure/CPT_table_scripts/UHC/input"
for item in os.listdir(input_path):
    path = os.path.join(input_path,item)
    tables = camelot.read_pdf(
        path,
        pages="all",
        flavor="stream"
    )
    all_tables=[]

    print(f"Found {len(tables)} tables for {item}")

    for table in tables:
        df = table.df

        all_tables.append({
            "page": table.page,
            "data": df.to_dict(orient="records")
        })
    
    output_path = f"/home/boston/Projects/PDF_structure/CPT_table_scripts/UHC/extracted_jsons/{item.split(".")[0]}.json"
    print(output_path)
    with open(output_path,"w") as f:
        print(len(all_tables))
        try:
            json.dump(all_tables,f,indent=4)
        except Exception as e:
            print(e)


'''combined = pd.concat(dfs, ignore_index=True)

#combined.to_csv("/home/boston/Projects/PDF_structure/table_scripts/extracted_table.csv", index=False)
combined.to_json("/home/boston/Projects/PDF_structure/table_scripts/extracted_table_ACDF.json", orient="records",indent=4)
'''