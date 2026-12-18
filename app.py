
import streamlit as st

from src.ai_pdf_assistant.rag.rag_pipeline import ask_pdf_question


# Page configuration
st.set_page_config(
    page_title="AI PDF Assistant",
    page_icon="📄",
    layout="centered"
)


# Application title
st.title("📄 AI PDF Assistant")

st.write(
    "Upload a PDF document and ask questions. "
    "AI will find answers from your document."
)


# PDF upload
uploaded_file = st.file_uploader(
    "Upload your PDF document",
    type=["pdf"]
)


# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Question input
question = st.chat_input("Ask a question about your PDF...")


if question:

    if uploaded_file is None:

        st.warning("Please upload a PDF document first.")

    else:

        # Display user question
        st.session_state.messages.append(
            {"role": "user", "content": question}
        )

        with st.chat_message("user"):
            st.markdown(question)

        # Save uploaded PDF temporarily
        import tempfile
        import os

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".pdf"
        ) as temp_file:

            temp_file.write(uploaded_file.getvalue())
            pdf_path = temp_file.name

        try:

            # Generate AI answer
            with st.chat_message("assistant"):

                with st.spinner("Reading PDF and generating answer..."):

                    answer = ask_pdf_question(
                        question,
                        pdf_path
                    )

                    st.markdown(answer)

            # Save assistant response
            st.session_state.messages.append(
                {"role": "assistant", "content": answer}
            )

        except Exception as error:

            st.error(f"Something went wrong: {error}")

        finally:

            if os.path.exists(pdf_path):
                os.remove(pdf_path)
