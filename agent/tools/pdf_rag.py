from dotenv import load_dotenv
load_dotenv()

from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from rank_bm25 import BM25Okapi
import os

embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
vectorstore = None
all_chunks = []
pdf_name = ""

def load_pdf(file_path: str) -> str:
    global vectorstore, all_chunks, pdf_name
    loader = PyPDFLoader(file_path)
    docs = loader.load()
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150
    )
    all_chunks = splitter.split_documents(docs)
    vectorstore = FAISS.from_documents(all_chunks, embeddings)
    pdf_name = os.path.basename(file_path)
    return f"✅ Loaded {len(all_chunks)} chunks from '{pdf_name}'. You can now ask questions about it."

def analyze_pdf(question: str) -> str:
    global vectorstore, all_chunks, pdf_name

    if vectorstore is None or len(all_chunks) == 0:
        return "❌ No PDF is currently loaded. Please upload a PDF first using the panel on the right."

    # Vector search
    vector_results = vectorstore.similarity_search(question, k=4)

    # BM25 keyword search
    tokenized = [d.page_content.split() for d in all_chunks]
    bm25 = BM25Okapi(tokenized)
    scores = bm25.get_scores(question.split())
    top_indices = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:4]
    bm25_results = [all_chunks[i] for i in top_indices]

    # Merge and deduplicate
    seen = set()
    merged = []
    for doc in vector_results + bm25_results:
        key = doc.page_content[:100]
        if key not in seen:
            merged.append(doc)
            seen.add(key)

    if not merged:
        return f"No relevant content found in '{pdf_name}' for your question."

    context_parts = []
    for doc in merged[:5]:
        page = doc.metadata.get('page', '?')
        content = doc.page_content.strip()
        context_parts.append(f"[Page {page}]:\n{content}")

    context = "\n\n---\n\n".join(context_parts)

    return f"📄 From '{pdf_name}':\n\n{context}"