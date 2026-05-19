import numpy as np

try:
    import faiss
    from sentence_transformers import SentenceTransformer
    FAISS_AVAILABLE = True
except ImportError:
    FAISS_AVAILABLE = False


SAMPLE_KNOWLEDGE = [
    {
        "id": "kb_001",
        "text": "Units exceeding 40,000 operating hours should undergo full inspection. Bearing wear and seal degradation are primary failure modes after extended operation.",
        "tags": ["maintenance", "operating_hours", "inspection"],
    },
    {
        "id": "kb_002",
        "text": "Carrier models manufactured before 2015 may have known compressor issues under high-load summer conditions. Check for service bulletin SB-2014-07.",
        "tags": ["manufacturer", "compressor", "service_bulletin"],
    },
    {
        "id": "kb_003",
        "text": "Recommended maintenance interval for commercial HVAC units is 6 months. Units in harsh environments (high dust, coastal) should be serviced every 3 months.",
        "tags": ["maintenance", "interval", "environment"],
    },
    {
        "id": "kb_004",
        "text": "Efficiency ratings below 12 SEER indicate aging equipment. Replacement typically becomes cost-effective when repair costs exceed 50% of unit value.",
        "tags": ["efficiency", "replacement", "cost"],
    },
    {
        "id": "kb_005",
        "text": "Refrigerant R-22 equipment requires phase-out compliance. Units still using R-22 must be retrofitted or replaced per EPA regulations.",
        "tags": ["refrigerant", "compliance", "EPA"],
    },
]


class KnowledgeBase:
    def __init__(self):
        self.chunks = SAMPLE_KNOWLEDGE
        self.index = None
        self.model = None

        if FAISS_AVAILABLE:
            self._build_index()

    def _build_index(self):
        self.model = SentenceTransformer("BAAI/bge-large-en-v1.5")
        texts = [c["text"] for c in self.chunks]
        embeddings = self.model.encode(texts, normalize_embeddings=True)
        embeddings = np.array(embeddings, dtype="float32")
        self.index = faiss.IndexFlatIP(embeddings.shape[1])
        self.index.add(embeddings)

    def retrieve(self, query: str, top_k: int = 3) -> list[dict]:
        if not FAISS_AVAILABLE or self.index is None:
            return self.chunks[:top_k]

        query_emb = self.model.encode([query], normalize_embeddings=True)
        query_emb = np.array(query_emb, dtype="float32")
        scores, indices = self.index.search(query_emb, top_k)

        results = []
        for score, idx in zip(scores[0], indices[0]):
            chunk = dict(self.chunks[idx])
            chunk["score"] = round(float(score), 4)
            results.append(chunk)
        return results
