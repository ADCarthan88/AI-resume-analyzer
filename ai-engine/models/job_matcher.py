from sentence_transformers import SentenceTransformer
import numpy as np
from typing import Dict, List, Tuple

class JobMatcher:
    def __init__(self):
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
    
    def match_jobs(self, resume_text: str, job_descriptions: List[str]) -> List[Tuple[int, float]]:
        resume_embedding = self.model.encode([resume_text])
        job_embeddings = self.model.encode(job_descriptions)
        
        similarities = np.dot(resume_embedding, job_embeddings.T)[0]
        matches = [(i, float(sim)) for i, sim in enumerate(similarities)]
        return sorted(matches, key=lambda x: x[1], reverse=True)
