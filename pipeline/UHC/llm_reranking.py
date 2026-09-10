import chromadb
import os
from openai import OpenAI
from dotenv import load_dotenv
from rank_bm25 import BM25Okapi
from langchain_community.retrievers import BM25Retriever
import numpy as np
from sentence_transformers import CrossEncoder

load_dotenv()
embedding_model_url=os.getenv("EMBEDDING_MODEL_URL")
embedding_model_name=os.getenv("EMBEDDING_MODEL_NAME")

reranking_model = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")

K=7

client = OpenAI(
    base_url = embedding_model_url,
    api_key="ollama"
)

CHROMA_DATA_PATH="/home/boston/Projects/PDF_structure/pipeline/UHC/chroma_db/"
COLLECTION_NAME="UHC_docs"

output_files_path="/home/boston/Projects/PDF_structure/pipeline/UHC/output_files/context_blocks.md"

chroma_client=chromadb.PersistentClient(path=CHROMA_DATA_PATH)


collection=chroma_client.get_collection(name=COLLECTION_NAME)


all_data = collection.get()

all_documents = all_data["documents"]
all_ids=all_data["ids"]
all_metadatas=all_data["metadatas"]
#distances=all_data["distances"]


query="What are the coverage guidelines for bariatric surgery"


#BM25 retrieval
tokenized_query = query.lower().split(" ")
corpus = [doc.lower().split(" ") for doc in all_documents]
bm25 = BM25Okapi(corpus=corpus)
doc_scores=bm25.get_scores(tokenized_query)
sorted_ids = np.argsort(doc_scores)[::-1]
selected_ids = sorted_ids[:20]
bm25_chunks=[all_documents[id] for id in selected_ids]
bm25_ids=[all_ids[id] for id in selected_ids]
bm25_metadatas=[all_metadatas[id] for id in selected_ids]

print(bm25_ids)
#Vector search retrieval
try:
    response=client.embeddings.create(
        input=query,
        model=embedding_model_name
    )
except Exception as e:
    print("Embedding failed")
    print(e)

query_embedding=response.data[0].embedding

retrieval_result = collection.query(query_embeddings=[query_embedding],n_results=20,include=["documents","distances","embeddings","metadatas"])

vector_ids=retrieval_result['ids'][0]
vector_embeddings=retrieval_result['embeddings'][0]
vector_chunks=retrieval_result['documents'][0]
vector_metadatas=retrieval_result['metadatas'][0]
vector_distances=retrieval_result['distances'][0]

print(vector_ids)

#Reranking bm25 chunks
print("Reranking bm25 chunks...")
ranks = reranking_model.rank(query,bm25_chunks)
top_bm25_ids = [rank["corpus_id"] for rank in ranks][:5]
top_bm25_scores = [rank["score"] for rank in ranks][:5]
selected_bm25_items = [(top_bm25_ids[id],top_bm25_scores[id],"BM25") for id in range(len(top_bm25_ids))]
#Reranking vector search chunks
print("Reranking vector search chunks...")
ranks = reranking_model.rank(query,vector_chunks)
top_vector_ids = [rank["corpus_id"] for rank in ranks][:5]
top_vector_scores = [rank["score"] for rank in ranks][:5]
selected_vector_items = [(top_vector_ids[id],top_vector_scores[id],"VS") for id in range(len(top_vector_ids))]
print(top_bm25_ids)
print(top_vector_ids)

print(selected_bm25_items)
print(selected_vector_items)
selected_items = selected_bm25_items+selected_vector_items
sorted_selected_items=sorted(selected_items,key = lambda x : x[1])[::-1]
print(sorted_selected_items)
seen_ids=[]
final_selected_items=[]
for item in sorted_selected_items:
    if item[0] not in seen_ids:
        final_selected_items.append(item)
        seen_ids.append(item[0])
print(final_selected_items)
final_selected_items=final_selected_items[:10]
print(final_selected_items)

final_chunks=[]
final_ids=[]
final_metadatas=[]
final_scores=[]
for item in final_selected_items:
    
    final_scores.append(item[1])
    if item[2]=="BM25":
        final_ids.append(bm25_ids[item[0]])
        final_chunks.append(bm25_chunks[item[0]])
        final_metadatas.append(bm25_metadatas[item[0]])
    elif item[2]=="VS":
        final_ids.append(vector_ids[item[0]])
        final_chunks.append(vector_chunks[item[0]])
        final_metadatas.append(vector_metadatas[item[0]])

with open(output_files_path,"w") as f:
    f.write("\n")
    f.write(f"# {query}\n")
    f.write("\n")
    counter=0
    for i in range(len(final_ids)):
        f.write(f"# Retrieved chunk - {counter+1}\n")
        f.write(f"# Doc id - {final_ids[i]}\n")
        f.write(f"# Chunk id - {final_metadatas[i]["chunk_id"]}\n")
        f.write(f"# Source Document - {final_metadatas[i]["source"]}\n")
        f.write(f"# Path - {final_metadatas[i]["path"]}\n")
        f.write(f"# Score - {final_scores[i]}\n")
        f.write(final_chunks[i])
        f.write("\n")
        f.write("\n")
        counter=counter+1
    f.write("\n")

