
from src.ai_pdf_assistant.rag.document_loader import extract_pdf_text
from src.ai_pdf_assistant.rag.text_chunker import split_text
from src.ai_pdf_assistant.rag.retriever import search_chunks
from src.ai_pdf_assistant.rag.llm_client import generate_answer


def ask_pdf_question(question, file_path):
    """Answer a question using information from a PDF."""

    # Step 1: Extract PDF text
    text = extract_pdf_text(file_path)

    if not text.strip():
        return "The PDF does not contain readable text."

    # Step 2: Split text into chunks
    chunks = split_text(
        text,
        chunk_size=500,
        overlap=50
    )

    # Step 3: Retrieve relevant chunks
    results = search_chunks(
    question,
    chunks,
    top_k=3,
    min_coverage=0.75
    )

    # Step 4: Check retrieval results
    if not results:
        return "I couldn't find relevant information in the PDF."

    # Step 5: Prepare context
    context = "\n".join(
        chunk for score, chunk in results
    )

    # Step 6: Generate AI answer
    answer = generate_answer(question, context)

    return answer
