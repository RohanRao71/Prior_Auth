import json
import os


def main(payer):

    path = f"/home/boston/Projects/PDF_structure/workflow/{payer}/table_files/output_jsons"
    input_path = f"/home/boston/Projects/PDF_structure/workflow/{payer}/jsons"
    os.makedirs(path,exist_ok=True)

    output={}

    for item in os.listdir(path):
        full_path = os.path.join(path,item)
        doc_name=item.split(".")[0].split("/")[-1]
        cpt_codes=[]
        with open(full_path,"r") as f:
            data = json.load(f)
        with open(f"{input_path}/{doc_name}.json","r") as f:
            json_data=json.load(f)
        for table in data:
            column_headers=[]
            curr_data = table.get("data")
            if len(curr_data[0])!=2:
                continue
            if curr_data[0].get("0") == "CPT Code" and curr_data[0].get("1") == "Description":
                column_headers.extend([curr_data[0]["0"],curr_data[0]["1"]])

            elif curr_data[0].get("0") == "HCPCS Code" and curr_data[0].get("1") == "Description":
                column_headers.extend([curr_data[0]["0"],curr_data[0]["1"]])
            else:
                continue
            for row in curr_data[1:]:
                output[row.get("0")] = {
                    "cpt":row.get("0"),
                    "procedure":row.get("1"),
                    "programs":[doc_name]
                }
                cpt_codes.append([row.get("0"),row.get("1")])
        json_data["CPT_codes"] = cpt_codes
        with open(f"{input_path}/{doc_name}.json","w") as f:
                json.dump(json_data,f,indent=4)
    cpt_map_path = f"/home/boston/Projects/PDF_structure/workflow/{payer}/CPT_map.json"
    with open(cpt_map_path,"w") as f:
        json.dump(output,f,indent=4)