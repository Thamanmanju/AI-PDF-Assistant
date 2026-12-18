
from src.ai_pdf_assistant.rag.rag_pipeline import ask_pdf_question


# PDF file path
file_path = "data/sample.pdf"

# User question
question = "What is the company's maternity leave policy?"

# Run the complete RAG pipeline
answer = ask_pdf_question(question, file_path)

# Display the result
print("\nUser Question:", question)
print("\nAI Answer:", answer)
