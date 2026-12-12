import json
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[2].as_posix()  # project root

def main(payer):

    with open(f"{BASE_DIR}/workflow/{payer}/table_files/extracted_master_table/extracted_table.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    result = data.get("result")

    columns = []

    output={}


    for table in result[0].get("tables"):

        rows=table.get("rows")

        for row in rows:

            for code in row.get("cpt_codes"):
                output[code] = {
                    "cpt":code,
                    "procedure":row.get("procedure"),
                    "pa_requirement": row.get("additional_information") + "\n" + row.get("third_column_text")
                }

            
        with open(f"{BASE_DIR}/workflow/{payer}/Master_table.json", "w", encoding="utf-8") as f:
            json.dump(output,f,indent=4)