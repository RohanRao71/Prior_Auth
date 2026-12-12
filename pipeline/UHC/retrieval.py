import chromadb
import json 
import os
from openai import OpenAI
from dotenv import load_dotenv
from rank_bm25 import BM25Okapi
from langchain_community.retrievers import BM25Retriever
import numpy as np
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[2].as_posix()  # project root

load_dotenv()
embedding_model_url=os.getenv("EMBEDDING_MODEL_URL")
embedding_model_name=os.getenv("EMBEDDING_MODEL_NAME")

K=7

client = OpenAI(
    base_url = embedding_model_url,
    api_key="ollama"
)

CHROMA_DATA_PATH=f"{BASE_DIR}/pipeline/UHC/chroma_db/"
COLLECTION_NAME="UHC_docs"

output_files_path=f"{BASE_DIR}/pipeline/UHC/output_files/context_blocks.md"
os.makedirs(os.path.dirname(output_files_path),exist_ok=True)

chroma_client=chromadb.PersistentClient(path=CHROMA_DATA_PATH)

collection=chroma_client.get_collection(name=COLLECTION_NAME)

question="What are the coverage guidelines for bariatric surgery"

try:
    response=client.embeddings.create(
        input=question,
        model=embedding_model_name
    )
except Exception as e:
    print("Embedding failed")
    print(e)

query_embedding=response.data[0].embedding

retrieval_result = collection.query(query_embeddings=[query_embedding],n_results=20,include=["documents","distances","embeddings","metadatas"])

ids=retrieval_result['ids']
embeddings=retrieval_result['embeddings']
chunks=retrieval_result['documents']
metadatas=retrieval_result['metadatas']
distances=retrieval_result['distances']

tokenized_query = question.lower().split(" ")
tokenized_docs = [chunk.lower().split(" ") for chunk in chunks[0]]
bm25 = BM25Okapi(tokenized_docs)

doc_scores=bm25.get_scores(tokenized_query)
print(doc_scores)

sorted_ids = np.argsort(doc_scores)[::-1]
print(sorted_ids)

selected_ids = sorted_ids[:K]
print(selected_ids)
#reranker_object = BM25Retriever()
#reranker.k=5
#reranker = reranker_object.from_texts(texts=tokenized_docs)
#result = reranker.invoke(query_tokens)
#print(len(result))

with open(output_files_path, "w", encoding="utf-8") as f:
    f.write("\n")
    f.write(f"# {question}\n")
    f.write("\n")
    counter=0
    for i in selected_ids:
        f.write(f"# Retrieved chunk - {counter+1}\n")
        f.write(f"# Chunk id - {metadatas[0][i]["chunk_id"]}\n")
        f.write(f"# Source Document - {metadatas[0][i]["source"]}\n")
        f.write(f"# Path - {metadatas[0][i]["path"]}\n")
        f.write(f"# Distance - {distances[0][i]}\n")
        f.write(f"# Score - {doc_scores[i]}\n")
        f.write(chunks[0][i])
        f.write("\n")
        counter=counter+1
    f.write("\n")

'''
with open(output_files_path, "a", encoding="utf-8") as f:
    f.write()'''