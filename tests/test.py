import json
import os
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[1].as_posix()  # project root

input_path = f"{BASE_DIR}/tests/output.json"

with open(input_path, "r", encoding="utf-8") as f:
    data = json.load(f)

output=[]

counter=1

for item in data:
    item["case_id"] = f"C{counter}"
    counter=counter+1

with open(input_path, "w", encoding="utf-8") as f:
    json.dump(data,f,indent=4)