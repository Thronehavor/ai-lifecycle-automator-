import os
import faiss
import numpy as np
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sentence_transformers import SentenceTransformer

app = FastAPI(title="AI Employee Lifecycle Intelligence Engine")

FAISS_INDEX_PATH = os.environ.get("FAISS_INDEX_PATH", "/app/data/faiss_index.bin")

# Embedding dimension for all-MiniLM-L6-v2
EMBEDDING_DIM = 384

print("Loading local embedding model. This may take a moment on startup...")
model = SentenceTransformer('all-MiniLM-L6-v2')

# Initialize FAISS Index
# Using Inner Product (IP) index which is equivalent to cosine similarity for normalized vectors
index = faiss.IndexFlatIP(EMBEDDING_DIM)
profiles = {} # In-memory map from vector index to profile data 

class CandidateProfile(BaseModel):
    id: str
    text: str

class MatchRequest(BaseModel):
    job_description: str
    top_k: int = 5

def get_embedding(text: str) -> np.ndarray:
    vector = model.encode(text)
    vector = np.array(vector, dtype='float32')
    # Normalize the vector for cosine similarity matching
    faiss.normalize_L2(np.array([vector]))
    return vector

@app.post("/index-profile")
async def index_profile(profile: CandidateProfile):
    try:
        vector = get_embedding(profile.text)
        vector_np = np.array([vector])
        
        # Add to FAISS index
        index.add(vector_np)
        
        # Store metadata mapping (index ID is the current total)
        current_id = index.ntotal - 1
        profiles[current_id] = profile.id
        
        return {"status": "success", "indexed_id": current_id}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/match-job")
async def match_roles(request: MatchRequest):
    if index.ntotal == 0:
        return {"matches": []}
        
    try:
        vector = get_embedding(request.job_description)
        vector_np = np.array([vector])
        
        # Search FAISS index
        k = min(request.top_k, index.ntotal)
        distances, indices = index.search(vector_np, k)
        
        results = []
        for dist, idx in zip(distances[0], indices[0]):
            results.append({
                "candidate_id": profiles.get(int(idx)),
                "similarity_score": float(dist)
            })
            
        return {"matches": results}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
