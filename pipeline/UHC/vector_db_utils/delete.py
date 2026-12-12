import chromadb
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[3].as_posix()  # project root

CHROMA_DATA_PATH=f"{BASE_DIR}/pipeline/UHC/chroma_db/"
COLLECTION_NAME="UHC_docs"

client = chromadb.PersistentClient(path=CHROMA_DATA_PATH)

#collection = client.get_or_create_collection(name=COLLECTION_NAME)

client.delete_collection(name=COLLECTION_NAME)

#print(collection.peek())
#print(collection.count())