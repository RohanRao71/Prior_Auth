import json 
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
embedding_model_url=os.getenv("EMBEDDING_MODEL_URL")
embedding_model_name=os.getenv("EMBEDDING_MODEL_NAME")

client = OpenAI(
    base_url = embedding_model_url,
    api_key="ollama"
)
query="Testing"
response = client.embeddings.create(
                model=embedding_model_name,
                input = query
            )
print(response.data[0].embedding)