import chromadb
import os 
import json 
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[3].as_posix()  # project root
CHROMA_DATA_PATH=f"{BASE_DIR}/pipeline/UHC/chroma_db/"
COLLECTION_NAME="UHC_docs"

client = chromadb.PersistentClient(path=CHROMA_DATA_PATH)

collection = client.get_or_create_collection(name=COLLECTION_NAME)

input_data_path = f"{BASE_DIR}/pipeline/UHC/output_jsons/merged_jsons"



id_count = 1

for item in os.listdir(input_data_path):
    full_path = os.path.join(input_data_path,item)
    doc_name = Path(full_path).name.split(".")[0].split("merged_")[-1]
    
    with open(full_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    print(f"Storing embeddings for document - {doc_name}")
    chunks=[]
    ids=[]
    embeddings=[]
    metadatas=[]
    b=False
    if doc_name=="bariatric-surgery-cs":
        b=True
    print(len(data["chunks"]))
    print(id_count)
    for id in range(len(data["chunks"])):
        '''if b:
            print(f"{item["id"]} - {item["path"]}")
        continue'''
        item=data["chunks"][id]
        chunks.append(item["content"])
        ids.append(str(id_count))
        embeddings.append(item["embedding"])
        curr_metadata={
            "chunk_id":item["id"],
            "source":data["document"]["filename"],
            "version":data["document"]["version"],
            "parent_section_id":item["parent_section_id"],
            "path":item["path"]
        }
        metadatas.append(curr_metadata)
        id_count+=1
    
    collection.add(ids=ids,documents=chunks,metadatas=metadatas,embeddings=embeddings)
print("Finished storing all embeddings")