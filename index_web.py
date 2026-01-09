from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_community.vectorstores import Chroma
from crawl_web import crawl_web

# URL target (pakai artikel spesifik lebih bagus)
url = "https://id.wikipedia.org/wiki/Kecerdasan_buatan"
text = crawl_web(url)

doc = Document(
    page_content=text,
    metadata={"source": url}
)

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50,
)

chunks = splitter.split_documents([doc])

embedding = SentenceTransformerEmbeddings(
    model_name="all-miniLM-L6-v2"
)

db = Chroma.from_documents(
    chunks,
    embedding,
    persist_directory="db"
)

#db.persist()
print("Website berhasil di-index ke Vector DB")