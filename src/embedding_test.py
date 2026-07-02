from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer("all-MiniLM-L6-v2")

resume_skill = "PySpark data processing"
jd_skill = "Apache Spark ETL pipeline development"

embedding_1 = model.encode([resume_skill])
embedding_2 = model.encode([jd_skill])

score = cosine_similarity(embedding_1, embedding_2)[0][0]

print("Similarity Score:", score)