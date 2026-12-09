import json
import os

def main(payer):

    path = f"/home/boston/Projects/PDF_structure/workflow/{payer}/table_files/output_jsons"
    input_path = f"/home/boston/Projects/PDF_structure/workflow/{payer}/jsons"
    os.makedirs(path,exist_ok=True)

    for item in os.listdir(path):

        codes=[]

        full_path = os.path.join(path,item)
        doc_name=item.split(".")[0].split("/")[-1]

        with open(full_path,"r") as f:
            data = json.load(f)

        for page in data:
            for row in page.get("data",None):
                value1 = row.get("1","").strip()
                value2=row.get("2","").strip()
                if not value1 and not value2:
                    continue
                if value1 and value1[0]=="+":
                    new_value1=value1[1:]
                else: new_value1=value1
                if value2 and value2[0]=="+" :
                    new_value2=value2[1:]
                else: new_value2=value2
                if new_value1 and new_value1.isdigit():
                    codes.append((value1,value2))
                elif new_value1 and new_value1[0].isalpha() and new_value1[1:5].isdigit():
                    codes.append((value1,value2))
                elif new_value1 and new_value1[-1].isalpha() and new_value1[0:4].isdigit():
                    codes.append((value1,value2))
                if new_value2 and new_value2.isdigit():
                    codes.append(value2)
                elif new_value2 and new_value2[0].isalpha() and new_value2[1:5].isdigit():
                    codes.append(value2)
                elif new_value2 and new_value2[-1].isalpha() and new_value2[0:4].isdigit():
                    codes.append(value2)
        print(codes)

        with open(f"{input_path}/{doc_name}.json","r") as f:
            json_data=json.load(f)

        json_data["CPT_codes"]=codes
        with open(f"{input_path}/{doc_name}.json","w") as f:
            json.dump(json_data,f,indent=4)
