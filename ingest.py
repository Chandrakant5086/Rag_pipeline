from  langchain_community.document_loaders  import PyPDFLoader  
from langchain_community.vectorstores import FAISS 
from  langchain_text_splitters import RecursiveCharacterTextSplitter
from  langchain_ollama import OllamaEmbeddings
import  os 
import warnings
warnings.filterwarnings("ignore")

 
DATA_PATH="data/Matering RAG.pdf"
DB_PATH='vectorstore'

loader=PyPDFLoader(DATA_PATH)
docs=loader.load()

# split the  document  
splitter=RecursiveCharacterTextSplitter(
    chunk_size=600,
    chunk_overlap=50
)
# after the  split the  chunks 
chunks=splitter.split_documents(docs)

# create the  vector using the embeeding vector 

embeddings=OllamaEmbeddings(
    model='nomic-embed-text:latest'
)

vector_db=FAISS.from_documents(chunks,embeddings,allow_dangerous_deserialization=True)

vector_db.save_local(DB_PATH)

print('document indexed  succusfully')

