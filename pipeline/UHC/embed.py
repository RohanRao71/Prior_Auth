import json 
import os
from openai import OpenAI
from dotenv import load_dotenv
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[2].as_posix()  # project root

load_dotenv()
embedding_model_url=os.getenv("EMBEDDING_MODEL_URL")
embedding_model_name=os.getenv("EMBEDDING_MODEL_NAME")

use_llama_cpp=False

if use_llama_cpp: 
    client=OpenAI(
    base_url="http://localhost:8080/v1",
    api_key="dummy"
)
else:
    client = OpenAI(
        base_url = embedding_model_url,
        api_key="ollama"
    )


input_path = f"{BASE_DIR}/pipeline/UHC/output_jsons/chunked_jsons"
os.makedirs(f"{BASE_DIR}/pipeline/UHC/output_jsons/embedded_jsons",exist_ok=True)
os.makedirs(f"{BASE_DIR}/pipeline/UHC/output_jsons/merged_jsons",exist_ok=True)


for item in os.listdir(input_path):
    full_path = os.path.join(input_path,item)
    doc_name = Path(full_path).name.split(".")[0].split("chunked_")[-1]
    with open(full_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    chunks = data["chunks"]
    new_chunks=[]
    counter=1
    print(f"Creating embeddings for {doc_name}")

    for item in chunks:
        content=item["content"]
        print(len(content))
        try:
            response = client.embeddings.create(
                model=embedding_model_name,
                input = f"title: {doc_name} | text: {content}"
            )
        except Exception as e:
            print(f"Embedding failed. Reason - {e}")
            exit()
        embeddings=response.data[0].embedding
        item["embedding"]=embeddings
        new_chunks.append(item)
        print(f"Completed chunk - {counter}/{len(chunks)}")
        counter+=1
        
    print(("\n"))
    data["chunks"]=new_chunks
    output_path_1=f"{BASE_DIR}/pipeline/UHC/output_jsons/embedded_jsons/embedded_{doc_name}.json"
    output_path_2 = f"{BASE_DIR}/pipeline/UHC/output_jsons/merged_jsons/merged_{doc_name}.json"
    with open(output_path_1, "w", encoding="utf-8") as f:
        json.dump(data,f,indent=2)
    with open(output_path_2, "w", encoding="utf-8") as f:
        json.dump(data,f,indent=2)
