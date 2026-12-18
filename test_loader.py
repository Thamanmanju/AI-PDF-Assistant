from src.ai_pdf_assistant.rag.document_loader import extract_pdf_text

pdf_path = "data/sample.pdf"

try:
    text = extract_pdf_text(pdf_path)

    print("PDF extraction successful!")
    print("\nExtracted content:")
    print(text[:1000])

except (FileNotFoundError, ValueError) as error:
    print("Error:", error)
