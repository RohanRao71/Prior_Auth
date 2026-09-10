import chromadb

CHROMA_DATA_PATH="/home/boston/Projects/PDF_structure/pipeline/UHC/chroma_db/"
COLLECTION_NAME="UHC_docs"

client = chromadb.PersistentClient(path=CHROMA_DATA_PATH)

#collection = client.get_or_create_collection(name=COLLECTION_NAME)

client.delete_collection(name=COLLECTION_NAME)

#print(collection.peek())
#print(collection.count())