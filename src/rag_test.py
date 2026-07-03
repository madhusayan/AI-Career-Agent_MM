# from services.document_loader import read_docx
# from services.rag_engine import SimpleRAGEngine
# from utils import DATA_PATH
#
#
# resume_path = DATA_PATH / "resume.docx"
#
# resume_text = read_docx(resume_path)
#
# rag = SimpleRAGEngine()
# rag.build_index(resume_text)
#
# questions = [
#     "Has the candidate worked with Apache Spark?",
#     "Does the candidate have AWS experience?",
#     "What data engineering projects has the candidate worked on?",
#     "Has the candidate worked on vendor management?"
# ]
#
# for question in questions:
#     print("\nQUESTION:", question)
#     results = rag.retrieve(question, top_k=3)
#
#     for chunk, score in results:
#         print("=" * 80)
#         print("Score:", score)
#         print(chunk[:500])
#
from services.document_loader import read_docx
from services.rag_engine import SimpleRAGEngine
from services.llm_service import call_llm
from utils import DATA_PATH


resume_path = DATA_PATH / "resume.docx"
resume_text = read_docx(resume_path)

rag = SimpleRAGEngine()
rag.build_index(resume_text)

# question = "Has the candidate worked with Apache Spark?"

questions = [
    "Has the candidate worked with Apache Spark?",
    "Does the candidate have AWS experience?",
    "What data engineering projects has the candidate worked on?",
    "Has the candidate worked on vendor management?"
]


for question in questions:
    print("\nQUESTION:", question)
    retrieved_chunks = rag.retrieve(question, top_k=3)

    for chunk, score in retrieved_chunks:
        print("Score:", score)
        print(chunk[:300])
        print("-" * 80)

    if rag.is_confident(retrieved_chunks):

        prompt = rag.build_rag_prompt(question, retrieved_chunks)

        response = call_llm(prompt)

        answer = response["message"]["content"]

    else:

        answer = "I could not find strong evidence in the resume to answer this question."

    print("\nFINAL ANSWER:")
    print(answer)
    best_score = retrieved_chunks[0][1]

    print(f"Confidence Score: {best_score:.2f}")