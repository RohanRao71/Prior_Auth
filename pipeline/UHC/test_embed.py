import json 
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
embedding_model_url=os.getenv("EMBEDDING_MODEL_URL")
embedding_model_name=os.getenv("EMBEDDING_MODEL_NAME")
print(embedding_model_name)
print(embedding_model_url)
client = OpenAI(
    base_url = embedding_model_url,
    api_key="ollama"
)

inp = "What is prior authorization?"

try:
    emb = client.embeddings.create(
        model=embedding_model_name,
        input=inp
    )

    embeddings=emb.data[0].embedding
    print("Completed")
    print(inp)
    print(embeddings[0:5])
except Exception as e:
    print(e)