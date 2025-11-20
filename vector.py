

#congiguration

from langchain.document_loaders import TextLoader
from langchain.text_splitters import CharacterTextSplitter # note older version of langchain = 0.1.9 is required
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.vectorstores import Chroma
from langchain.llms import Ollama
from langchain.chains import RetrievalQA
import os


#Configuration
TEXT_PATH = "Text for speech..txt"
DB_DIR = "./chrome_langchain_db"

# Toggle chunking: True recommended for long texts
CHUNK_DOCUMENTS = True
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# Sentence-Transformers model which is a good default for semantic embedding search.
HF_EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"


# Load the text 
loader = TextLoader(TEXT_PATH, encoding="utf-8")
raw_docs = loader.load()


#  Chunking 
if CHUNK_DOCUMENTS:
    splitter = CharacterTextSplitter(
        chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP
    )
    docs = splitter.split_documents(raw_docs)
else:
    docs = raw_docs


# Embeddings & VectorStore 

embeddings = HuggingFaceEmbeddings(model_name=HF_EMBEDDING_MODEL)

# Create a Chroma vectorstore.
vector_store = Chroma.from_documents(
    documents=docs,
    embedding=embeddings,
    persist_directory=DB_DIR,
    collection_name="Ambedkar_speech",
)




# Retriever & QA chain 
retriever = vector_store.as_retriever(search_kwargs={})


