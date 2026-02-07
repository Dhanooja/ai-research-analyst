"""
Document Processing + FAISS DB storing
"""
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
import faiss, numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

chunks = []
index = None

def process_pdf(file):
    global chunks, index
    
    reader = PdfReader(file)
    text = ""
    for p in reader.pages:
        text += p.extract_text()

    # chunk text
    chunks = [text[i:i+800] for i in range(0, len(text), 800)]
    
    embeddings = model.encode(chunks)
    index = faiss.IndexFlatL2(embeddings.shape[1])
    index.add(np.array(embeddings))

def retrieve(query, k=4):
    q_emb = model.encode([query])
    D, I = index.search(np.array(q_emb), k)
    return " ".join([chunks[i] for i in I[0]])