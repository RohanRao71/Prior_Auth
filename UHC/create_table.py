import json
import os


input_path = "/home/boston/Projects/PDF_structure/UHC/extracted_jsons"

for item in os.listdir(input_path):
    full_path = os.path.join(input_path,item)
    doc_name = item.split(".")[0].split("/")[-1]
    output=[]
    procedures=set()

    with open(full_path,"r") as file:
        data = json.load(file)
    counter=1
    for curr in data:
        curr_data=curr["data"]    
        col_names=[]
        for field in curr_data[0]:
            col_names.append(curr_data[0][field])
        temp={}
        for item in curr_data[1:]:
            if not item["0"]:
                output[-1]["Requirements"]+="\n"  
                output[-1]["Requirements"]+=item["1"]
                continue
            procedures.add(item["0"])
            temp={"id":f"S{counter}",
                  "Service":item["0"],
                  "Requirements":item["1"]}
            counter=counter+1
            output.append(temp)
    print(procedures)
    with open(f"//home/boston/Projects/PDF_structure/UHC/procedure_directory/{doc_name}.txt","w", encoding="utf-8") as f:

        for procedure in output:
            f.write(f"{procedure["id"]} | ")
            split=procedure[col_names[0]].splitlines()
            for item in split:
                f.write(item)
            f.write("\n")
    with open(f"/home/boston/Projects/PDF_structure/UHC/output_table_json/{doc_name}.json","w") as f:
        json.dump(output,f,indent=4)


'''    final_output=[]
    for i in range(len(output)):
        if output[i][col_names[0]]:
            latest=output[i]
            final_output.append(latest)
            continue
        new_str=latest[col_names[1]]
        new_str+="\n"
        new_str+=output[i][col_names[1]]
        final_output.append({
            col_names[0]:latest[col_names[0]],
            col_names[1]:new_str
        })'''


    