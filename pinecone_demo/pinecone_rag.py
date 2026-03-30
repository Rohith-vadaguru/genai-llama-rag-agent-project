from pinecone import Pinecone, ServerlessSpec
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.vector_stores.pinecone import PineconeVectorStore
from llama_index.core import StorageContext

#  API KEY
PINECONE_API_KEY = "pcsk_6aqEDj_6AbMZLhtbw8KoeNSosQkonMZjLWacmXfJNkLooX6Jz7QmQzZRtt87yvuXWtYFqy"

pc = Pinecone(api_key=PINECONE_API_KEY)

# Index name
index_name = "rag-demo"

# Create index if not exists
existing_indexes = [i["name"] for i in pc.list_indexes()]

if index_name not in existing_indexes:
    pc.create_index(
        name=index_name,
        dimension=384,
        metric="cosine",
        spec=ServerlessSpec(
            cloud="aws",
            region="us-east-1"
        )
    )

# Connect
pinecone_index = pc.Index(index_name)

# Load documents
documents = SimpleDirectoryReader("../rag/documents").load_data()

# Embedding model
embed_model = HuggingFaceEmbedding(model_name="all-MiniLM-L6-v2")

# Vector store
vector_store = PineconeVectorStore(pinecone_index=pinecone_index)

# Storage context
storage_context = StorageContext.from_defaults(vector_store=vector_store)

# Create index
index = VectorStoreIndex.from_documents(
    documents,
    storage_context=storage_context,
    embed_model=embed_model
)

#  SIMPLE RETRIEVAL (NO OPENAI)
retriever = index.as_retriever()

nodes = retriever.retrieve("What is AI?")

print("\nRetrieved Results:\n")

for node in nodes:
    print(node.text)