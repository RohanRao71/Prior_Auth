import chromadb
import os
from openai import OpenAI
from dotenv import load_dotenv
from rank_bm25 import BM25Okapi
from langchain_community.retrievers import BM25Retriever
import numpy as np
from sentence_transformers import CrossEncoder,SentenceTransformer
import json
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[2].as_posix()  # project root

load_dotenv()
embedding_model_url=os.getenv("EMBEDDING_MODEL_URL")
embedding_model_name=os.getenv("EMBEDDING_MODEL_NAME")
hf_token = os.getenv("HF_TOKEN")

reranking_model = CrossEncoder(model_name_or_path="cross-encoder/ms-marco-MiniLM-L-6-v2",token=hf_token)

K=5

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

cpt_map_path=f"{BASE_DIR}/table_scripts/UHC/policy_docs/CPT_map.json"

with open(cpt_map_path, "r", encoding="utf-8") as f:
    cpt_map = json.load(f)

CHROMA_DATA_PATH=f"{BASE_DIR}/pipeline/UHC/chroma_db/"
COLLECTION_NAME="UHC_docs"

output_files_path=f"{BASE_DIR}/pipeline/UHC/output_files/context_blocks.md"
os.makedirs(os.path.dirname(output_files_path),exist_ok=True)

chroma_client=chromadb.PersistentClient(path=CHROMA_DATA_PATH)


collection=chroma_client.get_collection(name=COLLECTION_NAME)


all_data = collection.get()

all_documents = all_data["documents"]
all_ids=all_data["ids"]
all_metadatas=all_data["metadatas"]
#distances=all_data["distances"]

#query="What are the medical necessity guidelines for bariatric surgery"

def answer(input_details):

    cpt = input_details.get("CPT", input_details.get("cpt"))
    cpt_data=cpt_map.get(cpt,None)
    procedure = cpt_data.get("Description",None)
    policy_name = cpt_data.get("source",None)   

    query = input(f"Ask a question about the procedure {procedure}: ")

    input_details["question"]=query
    #BM25 retrieval
    query = query +" " + procedure + " " + policy_name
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
            input=f"task: Retrieve semantically similar text | query: {query}",
            model=embedding_model_name
        )

    except Exception as e:
        import traceback
        print("Embedding failed")
        print(e)
        exit()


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
    top_vector_ids = [rank["corpus_id"] for rank in ranks]
    top_vector_scores = [rank["score"] for rank in ranks]
    selected_vector_items = [(top_vector_ids[id],top_vector_scores[id],"VS") for id in range(len(top_vector_ids))]
    print(top_bm25_ids)
    print(top_vector_ids)

    #print(selected_bm25_items)
    #print(selected_vector_items)
    selected_items = selected_bm25_items+selected_vector_items
    sorted_selected_items=sorted(selected_items,key = lambda x : x[1])[::-1]
    print(sorted_selected_items)


    final_chunks=[]
    final_ids=[]
    final_metadatas=[]
    final_scores=[]

    print(len(sorted_selected_items))
    seen_ids=[]
    for item in sorted_selected_items:
        if vector_ids[item[0]] in seen_ids or bm25_ids[item[0]] in seen_ids:
            continue
        final_scores.append(item[1])
        if item[2]=="BM25":
            final_ids.append(bm25_ids[item[0]])
            seen_ids.append(bm25_ids[item[0]])
            final_chunks.append(bm25_chunks[item[0]])
            final_metadatas.append(bm25_metadatas[item[0]])
        elif item[2]=="VS":
            final_ids.append(vector_ids[item[0]])
            seen_ids.append(vector_ids[item[0]])
            final_chunks.append(vector_chunks[item[0]])
            final_metadatas.append(vector_metadatas[item[0]])
    print(final_ids)
    print(len(final_ids))
    print(len(final_chunks))
    print(len(final_metadatas))
    print(len(final_scores))

    context_str=""

    with open(output_files_path, "w", encoding="utf-8") as f:
        f.write("\n")
        f.write(f"## {query}\n")
        f.write("\n")
        counter=0
        for i in range(K):
            f.write(f"#### Retrieved chunk - {counter+1}\n")
            f.write(f"#### Doc id - {final_ids[i]}\n")
            f.write(f"#### Chunk id - {final_metadatas[i]["chunk_id"]}\n")
            f.write(f"#### Source Document - {final_metadatas[i]["source"]}\n")
            f.write(f"#### Path - {final_metadatas[i]["path"]}\n")
            f.write(f"#### Score - {final_scores[i]}\n")
            f.write(final_chunks[i])
            f.write("\n")
            f.write("\n")
            context_str+=final_chunks[i]
            context_str+="\n"
            counter=counter+1
        f.write("\n")
    return {
        "input_details":input_details,
        "cpt_data":cpt_data,
        "context":context_str
    }
