import os
from pathlib import Path
import numpy as np
from sentence_transformers import SentenceTransformer

from config import DATA_DIRS, MODEL_NAME
from utils import strip_doc_noise, normalize_company

class EmbeddingRetriever:
    """Stateful embedding-based retriever using Sentence Transformers and numpy dot-product."""
    
    def __init__(self, model_name: str = MODEL_NAME):
        self.model_name = model_name
        self.model = None
        self.docs = []  # List of dicts: {"text": str, "company": str}
        self.embeddings = None  # Numpy array of pre-computed embeddings
        
    def lazy_init(self):
        """Lazy load the SentenceTransformer model to optimize startup time."""
        if self.model is None:
            self.model = SentenceTransformer(self.model_name)
            
    def load_and_embed_corpus(self):
        """Walk through data directories, parse documents, and pre-compute semantic embeddings."""
        self.lazy_init()
        docs = []
        
        # Load raw files
        for directory in DATA_DIRS:
            if not directory.exists():
                continue
            directory_company = normalize_company(directory.name)
            for root, _, files in os.walk(directory):
                for name in files:
                    if not name.lower().endswith((".txt", ".md", ".html")):
                        continue
                    path = Path(root) / name
                    try:
                        content = path.read_text(encoding="utf-8", errors="ignore")
                    except OSError:
                        continue
                    content = strip_doc_noise(content)
                    if content:
                        docs.append({"text": content, "company": directory_company})
                        
        if not docs:
            raise RuntimeError("No support documents found in the provided data paths.")
            
        self.docs = docs
        texts = [doc["text"] for doc in docs]
        
        # Compute embeddings once on program initialization
        # We specify normalize_embeddings=True so that L2 norm is 1 (cosine sim is simple dot product)
        embeddings_list = self.model.encode(texts, normalize_embeddings=True, show_progress_bar=False)
        self.embeddings = np.array(embeddings_list)
        
    def retrieve_best_doc(self, query: str, company: str) -> tuple[str, float, str]:
        """Perform semantic search using cosine similarity on company-filtered documents."""
        if not self.docs or self.embeddings is None:
            raise RuntimeError("Retriever has not been initialized with a corpus.")
            
        self.lazy_init()
        
        # 1. Filter documents and their pre-computed embeddings by company
        normalized_company = normalize_company(company)
        indices = [i for i, doc in enumerate(self.docs) if doc["company"] == normalized_company]
        
        # Fallback to all documents if no matches or company is blank/unknown
        if not indices:
            indices = list(range(len(self.docs)))
            
        filtered_docs = [self.docs[i] for i in indices]
        filtered_embs = self.embeddings[indices]
        
        # 2. Encode the query
        query_emb = self.model.encode(query, normalize_embeddings=True, show_progress_bar=False)
        
        # 3. Calculate cosine similarity using numpy dot-product (both query & corpus are unit vectors)
        scores = np.dot(filtered_embs, query_emb)
        
        # 4. Find the best match
        best_idx = int(scores.argmax())
        best_score = float(scores[best_idx])
        best_doc = filtered_docs[best_idx]
        
        return best_doc["text"], best_score, best_doc["company"]
