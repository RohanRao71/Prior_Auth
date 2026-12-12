import os
import json
from pathlib import Path
from reducto import Reducto
from dotenv import load_dotenv
BASE_DIR = Path(__file__).resolve().parents[2].as_posix()  # project root

load_dotenv()

reducto_api_key = os.getenv("REDUCTO_API_KEY")

client = Reducto(
    api_key=reducto_api_key
)

def main(payer,input_path):

    pdf_path = Path(f"{BASE_DIR}/table_scripts/UHC/input/UHC_Master_Table.pdf")

    schema = {
        "type": "object",
        "properties": {
            "document_metadata": {
                "type": "object",
                "properties": {
                    "document_title": {
                        "type": "string"
                    },
                    "effective_date": {
                        "type": "string"
                    }
                },
                "required": [
                    "document_title",
                    "effective_date"
                ]
            },
            "tables": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "rows": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "procedure": {
                                        "type": "string"
                                    },
                                    "additional_information": {
                                        "type": "string"
                                    },
                                    "third_column_text": {
                                        "type": "string"
                                    },
                                    "cpt_codes": {
                                        "type": "array",
                                        "items": {
                                            "type": "string"
                                        }
                                    },
                                    "pages": {
                                        "type": "array",
                                        "items": {
                                            "type": "integer"
                                        }
                                    }
                                },
                                "required": [
                                    "procedure",
                                    "additional_information",
                                    "third_column_text",
                                    "cpt_codes",
                                    "pages"
                                ]
                            }
                        }
                    },
                    "required": [
                        "rows"
                    ]
                }
            }
        },
        "required": [
            "document_metadata",
            "tables"
        ]
    }


    config = {
        "instructions": {
            "schema": schema,
            "system_prompt": """
    Extract the document metadata and all procedure tables from the
    entire document into structured JSON.

    DOCUMENT METADATA
    - Extract the document title and effective date.

    TABLE EXTRACTION
    - The document contains 32 pages. Extract all relevant procedure
    categories from the entire document.
    - Do not stop after extracting the first page or first few pages.
    - Preserve the order of procedure categories as they appear.
    - Each distinct procedure or service category should produce
    one output record.
    - Combine multiple physical CPT-code rows belonging to the same
    procedure into one record.
    - Collect all CPT/HCPCS codes belonging to that procedure into
    its cpt_codes list.
    - Preserve the complete third-column text associated with that
    procedure, including codes, instructions, restrictions,
    exceptions, and explanatory notes.

    CONTINUATION PAGES
    - Tables may continue onto subsequent pages.
    - Recognize continuation labels such as "(cont.)".
    - A continuation of an existing procedure must be added to
    that procedure's record rather than treated as a new category.
    - Do not omit procedure categories appearing on continuation
    pages or later pages.
    - If a table continues across pages, preserve the association
    between each procedure and its codes and authorization
    instructions.

    OUTPUT FIELDS
    - document_metadata: document title and effective date.
    - tables: a list of logical tables.
    - page_start and page_end: first and last pages of each table.
    - rows: one record per distinct procedure or service category.
    - procedure: procedure or service name.
    - additional_information: associated second-column information.
    - third_column_text: complete associated third-column text.
    - cpt_codes: all CPT/HCPCS codes associated with the procedure.

    EXTRACTION RULES
    - Preserve the original wording.
    - Keep CPT/HCPCS codes as strings.
    - Preserve the order in which codes appear.
    - Do not limit the number of codes per procedure.
    - Do not omit explanatory text or authorization exceptions.
    - Do not combine different procedure categories into one record.
    - Use an empty string for missing text and an empty list when
    no CPT/HCPCS codes are present.
    - Do not invent values or codes.
    - Follow the supplied JSON schema.
    """
        },
        "settings": {
            "citations": {
                "enabled": False,
                "numerical_confidence": False
            },
            "include_images": False,
            "optimize_for_latency": False
        }
    }


    upload = client.upload(file=pdf_path)


    response = client.extract.run(
        input=upload.file_id,
        instructions=config["instructions"],
        settings=config["settings"]
    )

    # Convert the complete response to a dictionary
    output = response.model_dump(mode="json")

    # Save the response
    output_path = Path(f"{BASE_DIR}/workflow/{payer}/table_files/extracted_master_table/extracted_table.json")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8") as f:
        json.dump(
            output,
            f,
            indent=2,
            ensure_ascii=False
        )

    print(f"Output saved to: {output_path}")