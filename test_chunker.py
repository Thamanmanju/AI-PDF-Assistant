
from src.ai_pdf_assistant.rag.document_loader import extract_pdf_text
from src.ai_pdf_assistant.rag.text_chunker import split_text

# Step 1: Extract PDF text
text = extract_pdf_text("data/sample.pdf")

# Step 2: Split text into chunks
chunks = split_text(text, chunk_size=500, overlap=50)

# Step 3: Display results
print("Total chunks:", len(chunks))

for index, chunk in enumerate(chunks, start=1):
    print(f"\n--- Chunk {index} ---")
    print(chunk)
