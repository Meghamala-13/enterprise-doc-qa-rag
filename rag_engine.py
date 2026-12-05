import os
import time
import faiss
import numpy as np
import requests
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv

load_dotenv()


class EnterpriseRAGEngine:
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        # Load lightweight local embedding model (runs smoothly on CPU)
        self.embedder = SentenceTransformer(model_name)
        self.dimension = self.embedder.get_sentence_embedding_dimension()
        self.index = None
        self.chunks = []  # Stores dicts: {"text": str, "page": int, "source": str}

    def extract_and_chunk(self, pdf_path: str, chunk_size: int = 500, overlap: int = 100):
        """Extracts text from PDF pages and splits into overlapping word chunks."""
        reader = PdfReader(pdf_path)
        filename = os.path.basename(pdf_path)
        new_chunks = []

        for page_num, page in enumerate(reader.pages, start=1):
            raw_text = page.extract_text() or ""
            words = raw_text.split()
            if not words:
                continue

            step = max(1, chunk_size - overlap)
            for i in range(0, len(words), step):
                chunk_words = words[i : i + chunk_size]
                chunk_text = " ".join(chunk_words)
                new_chunks.append({
                    "text": chunk_text,
                    "page": page_num,
                    "source": filename
                })

        return new_chunks

    def build_index(self, pdf_path: str):
        """Generates dense embeddings and builds a Cosine Similarity FAISS index."""
        start_time = time.time()
        self.chunks = self.extract_and_chunk(pdf_path)

        if not self.chunks:
            raise ValueError("No readable text found in the uploaded PDF.")

        texts = [c["text"] for c in self.chunks]
        embeddings = self.embedder.encode(texts, convert_to_numpy=True).astype("float32")

        # Normalize vectors so Inner Product equals Cosine Similarity
        faiss.normalize_L2(embeddings)
        self.index = faiss.IndexFlatIP(self.dimension)
        self.index.add(embeddings)

        indexing_time = round(time.time() - start_time, 2)
        return {
            "total_chunks": len(self.chunks),
            "indexing_time_sec": indexing_time
        }

    def retrieve(self, query: str, top_k: int = 3):
        """Retrieves top-k most semantically similar document chunks."""
        if self.index is None or not self.chunks:
            raise RuntimeError("Index is empty. Please upload a PDF document first.")

        start_time = time.time()
        query_vec = self.embedder.encode([query], convert_to_numpy=True).astype("float32")
        faiss.normalize_L2(query_vec)

        scores, indices = self.index.search(query_vec, min(top_k, len(self.chunks)))
        retrieval_ms = round((time.time() - start_time) * 1000, 2)

        results = []
        for score, idx in zip(scores[0], indices[0]):
            if idx != -1:
                item = self.chunks[idx].copy()
                item["similarity_score"] = round(float(score), 4)
                results.append(item)

        return results, retrieval_ms

    def generate_answer(self, query: str, retrieved_chunks: list):
        """Generates a grounded answer using retrieved context and prompt guardrails."""
        context_block = "\n\n".join(
         [f"[Source: {c['source']}, Page {c['page']}]\n{c['text']}" for c in retrieved_chunks]
     )

        system_prompt = (
            "You are an Enterprise Document Q&A Assistant. Answer the user's question strictly "
            "using ONLY the provided context snippets. Always cite the page number(s) in brackets "
            "like [Page X]. If the answer is not present in the context, respond exactly with: "
            "'I cannot find this information in the uploaded document.' Do not guess or fabricate facts."
        )

        user_prompt = f"Context:\n{context_block}\n\nQuestion: {query}\nAnswer:"

        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            return (
                "API key not found in .env. Top matching excerpt from "
                f"[Page {retrieved_chunks[0]['page']}]: {retrieved_chunks[0]['text'][:350]}..."
            )

        response = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": "llama-3.1-8b-instant",
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                "temperature": 0.1,
                "max_tokens": 512
            },
            timeout=20
        )
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"].strip()