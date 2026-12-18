
from src.ai_pdf_assistant.rag.document_loader import extract_pdf_text
from src.ai_pdf_assistant.rag.text_chunker import split_text
from src.ai_pdf_assistant.rag.retriever import search_chunks

# Step 1: Extract PDF text
text = extract_pdf_text("data/sample.pdf")

# Step 2: Create chunks
chunks = split_text(text, chunk_size=500, overlap=50)

# Step 3: Ask a question
query = "What is the company's maternity leave policy?"

# Step 4: Search relevant chunks
results = search_chunks(query, chunks, top_k=3, min_coverage=0.75)

# Step 5: Display results
print("User Question:", query)
print("\nSearch Results:")

if results:
    for score, chunk in results:
        print(f"\nRelevance Score: {score}")
        print(chunk)
else:
    print("No relevant information found.")
