from llama_index.core import SimpleDirectoryReader, VectorStoreIndex
from llama_index.core.node_parser import SimpleNodeParser
from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.core import StorageContext
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
import chromadb

# Load documents
documents = SimpleDirectoryReader("./documents").load_data()

# Chunking
parser = SimpleNodeParser.from_defaults(chunk_size=200, chunk_overlap=20)
nodes = parser.get_nodes_from_documents(documents)

# Chroma DB
chroma_client = chromadb.Client()
collection = chroma_client.create_collection("rag_collection")
vector_store = ChromaVectorStore(chroma_collection=collection)

# Storage
storage_context = StorageContext.from_defaults(vector_store=vector_store)

# FREE embedding model
embed_model = HuggingFaceEmbedding(model_name="all-MiniLM-L6-v2")

# Index
index = VectorStoreIndex(
    nodes,
    storage_context=storage_context,
    embed_model=embed_model
)

# Save
index.storage_context.persist(persist_dir="./storage")

print("RAG pipeline completed successfully!")