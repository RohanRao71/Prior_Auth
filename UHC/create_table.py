import json
from pathlib import Path
import os
import shutil
BASE_DIR = Path(__file__).resolve().parents[1].as_posix()  # project root

def main(payer):

    base_path = Path(
        f"{BASE_DIR}/workflow/{payer}"
    )

    input_path = base_path / "table_files" / "output_jsons"
    txt_output_path = base_path / "doc_list" / "procedure_directory"
    json_output_path = base_path / "doc_list" / "json"


    txt_output_path.mkdir(parents=True, exist_ok=True)
    json_output_path.mkdir(parents=True, exist_ok=True)
    input_files = sorted(input_path.glob("*.json"))

    if not input_files:
        print(f"No JSON files found in {input_path}")
        return

    for file_path in input_files:

        doc_name = file_path.stem

        output = []
        procedures = set()
        counter = 1

        try:
            with open(file_path, "r", encoding="utf-8") as file:
                data = json.load(file)

        except (json.JSONDecodeError, OSError) as e:
            print(f"Failed to read {file_path}: {e}")
            continue


        for curr in data:

            curr_data = curr.get("data", [])

            if not curr_data:
                continue

            for row in curr_data[1:]:

                service = str(row.get("0") or "").strip()
                requirements = str(row.get("1") or "").strip()

                if not service:

                    if output:
                        if requirements:
                            existing = output[-1]["Requirements"]

                            if existing:
                                output[-1]["Requirements"] += "\n"

                            output[-1]["Requirements"] += requirements

                    else:
                        print(
                            f"Warning: Continuation row without a "
                            f"preceding service in {doc_name}: {row}"
                        )

                    continue


                procedures.add(service)


                temp = {
                    "id": f"S{counter}",
                    "Service": service,
                    "Requirements": requirements
                }

                output.append(temp)
                counter += 1


        print(f"\nDocument: {doc_name}")
        print(f"Unique services: {procedures}")


        txt_file_path = txt_output_path / f"{doc_name}.txt"

        try:
            with open(txt_file_path, "w", encoding="utf-8") as file:

                for procedure in output:
                    service = procedure["Service"].replace("\n", " ").strip()

                    file.write(f'{procedure["id"]} | {service}\n')

        except OSError as e:
            print(f"Failed to write {txt_file_path}: {e}")
            continue

        json_file_path = json_output_path / f"{doc_name}.json"

        try:
            with open(json_file_path, "w", encoding="utf-8") as file:
                json.dump(output, file, indent=4, ensure_ascii=False)

        except OSError as e:
            print(f"Failed to write {json_file_path}: {e}")
            continue

        print(f"TXT saved: {txt_file_path}")
        print(f"JSON saved: {json_file_path}")

    print("\nProcessing complete.")

    for filename in os.listdir(input_path):
        file_path = os.path.join(input_path, filename)
        try:
            if os.path.isfile(file_path) or os.path.islink(file_path):
                os.remove(file_path)  
            elif os.path.isdir(file_path):
                shutil.rmtree(file_path)  
        except Exception as e:
            print(f'Failed to delete {file_path}. Reason: {e}')

