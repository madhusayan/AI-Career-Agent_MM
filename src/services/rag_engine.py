from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


class SimpleRAGEngine:
    def __init__(self, model_name="all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)
        self.chunks = []
        self.embeddings = None

    def chunk_text(self, text, chunk_size=500, overlap=100):
        """
        Splits text into overlapping chunks.
        """
        chunks = []
        start = 0

        while start < len(text):
            end = start + chunk_size
            chunk = text[start:end]
            chunks.append(chunk)
            start += chunk_size - overlap

        return chunks

    def build_index(self, text):
        """
        Creates chunks and embeddings.
        """
        self.chunks = self.chunk_text(text, chunk_size=800, overlap=150)
        self.embeddings = self.model.encode(self.chunks)

    def retrieve(self, query, top_k=3):
        """
        Retrieves top matching chunks for a query.
        """
        query_embedding = self.model.encode([query])

        scores = cosine_similarity(query_embedding, self.embeddings)[0]

        ranked_results = sorted(
            zip(self.chunks, scores),
            key=lambda x: x[1],
            reverse=True
        )

        return ranked_results[:top_k]

    def build_rag_prompt(self, question, retrieved_chunks):
        """
        Builds a prompt using retrieved chunks and user question.
        """
        context = ""

        for i, (chunk, score) in enumerate(retrieved_chunks, start=1):
            context += f"\nChunk {i}:\n{chunk}\n"

        prompt = f"""
    You are an AI assistant answering questions using only the provided context.

    Context:
    {context}

    Question:
    {question}

    Rules:
    - Answer only using the context.
    - If the answer is not found in the context, say: "I could not find this information in the provided document."
    - Do not invent information.
    - Keep the answer clear and concise.
    """
        return prompt

    def is_confident(self, retrieved_chunks, threshold=0.40):
        """
        Returns True if at least one retrieved chunk meets the confidence threshold.
        """
        if not retrieved_chunks:
            return False

        best_score = retrieved_chunks[0][1]

        return best_score >= threshold

