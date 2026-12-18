
from src.ai_pdf_assistant.rag.document_loader import extract_pdf_text
from src.ai_pdf_assistant.rag.text_chunker import split_text
from src.ai_pdf_assistant.rag.retriever import search_chunks
from src.ai_pdf_assistant.rag.llm_client import generate_answer


# Step 1: Extract PDF text
text = extract_pdf_text("data/sample.pdf")


# Step 2: Split text into chunks
chunks = split_text(
    text,
    chunk_size=500,
    overlap=50
)


# Step 3: Get user's question
question = "What is the company's maternity leave policy?"


# Step 4: Retrieve relevant chunks
results = search_chunks(
    question,
    chunks,
    top_k=3,
    min_score=3
)


# Step 5: Check whether relevant information exists
if not results:

    print("\nNo relevant information found in the PDF.")

else:

    # Step 6: Prepare context
    context = "\n".join(
        chunk for score, chunk in results
    )

    # Step 7: Generate AI answer
    answer = generate_answer(question, context)

    # Step 8: Display result
    print("\nUser Question:", question)

    print("\nRetrieved Chunks:", len(results))

    print("\nAI Generated Answer:")
    print(answer)
