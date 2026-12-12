import cohere
import chromadb
from dotenv import load_dotenv
import numpy as np
from openai import OpenAI
import os
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[2].as_posix()  # project root

load_dotenv()

embedding_model_url=os.getenv("EMBEDDING_MODEL_URL")
embedding_model_name=os.getenv("EMBEDDING_MODEL_NAME")

co = cohere.ClientV2()

CHROMA_DATA_PATH=f"{BASE_DIR}/pipeline/UHC/chroma_db/"
COLLECTION_NAME="UHC_docs"

use_llama_cpp=True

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

docs = [

    "Carson City is the capital city of the American state of Nevada.",

    "The Commonwealth of the Northern Mariana Islands is a group of islands in the Pacific Ocean. Its capital is Saipan.",

    "Capitalization or capitalisation in English grammar is the use of a capital letter at the start of a word. English usage varies from capitalization in other languages.",

    "Washington, D.C. (also known as simply Washington or D.C., and officially as the District of Columbia) is the capital of the United States. It is a federal district.",

    "Capital punishment has existed in the United States since beforethe United States was a country. As of 2017, capital punishment is legal in 30 of the 50 states.",

]

query="What is the capital of the United States?"

response = co.rerank(
    model = "rerank-v4.0-pro",
    query=query,
    documents=docs,
    top_n=3
)

print(response.results)