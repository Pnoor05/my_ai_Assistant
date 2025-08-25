import chromadb
from chromadb.utils import embedding_functions

client = chromadb.PersistentClient(path="./memory")
embedding_func = embedding_functions.DefaultEmbeddingFunction()
collection = client.get_or_create_collection(
    name="assistant_memory",
    embedding_function=embedding_func
)

def store_memory(text, metadata=None):
    if metadata is None:
        metadata = {}
    collection.add(
        documents=[text],
        metadatas=[metadata],
        ids=[str(len(collection.get()["ids"]))]
    )

def recall_memory(query, n_results=2):
    results = collection.query(
        query_texts=[query],
        n_results=n_results
    )
    return "\n".join(results["documents"][0]) if results["documents"] else "No relevant memories"