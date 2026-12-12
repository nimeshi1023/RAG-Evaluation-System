
import streamlit as st

from src.document_loader import load_documents
from src.text_chunking import create_chunks
from src.embeddings import model, generate_embeddings
from src.retrieval import create_vector_index, retrieve_documents
from src.generation import generate_answer


st.set_page_config(
    page_title="RAG Evaluation System",
    page_icon="📚",
    layout="wide"
)

st.title("📚 RAG Evaluation System")

st.write(
    "Ask questions based on your uploaded public documents."
)


@st.cache_resource
def initialize_rag():

    documents = load_documents()

    if not documents:
        raise ValueError(
            "No PDF documents found in the documents folder."
        )

    chunks = create_chunks(documents)

    if not chunks:
        raise ValueError("No text chunks generated.")

    embeddings = generate_embeddings(chunks)

    index = create_vector_index(embeddings)

    return chunks, index


question = st.text_input(
    "Enter your question:"
)

if st.button("Generate Answer"):

    if not question.strip():

        st.warning("Please enter a question.")

    else:

        try:

            with st.spinner("Loading documents and searching..."):

                chunks, index = initialize_rag()

                retrieved_docs = retrieve_documents(
                    question,
                    model,
                    index,
                    chunks,
                    k=3
                )

            if not retrieved_docs:

                st.warning("No relevant documents found.")

            else:

                with st.spinner("Generating answer..."):

                    answer = generate_answer(
                        question,
                        retrieved_docs
                    )

                st.subheader("Generated Answer")

                st.write(answer)

                st.divider()

                

        except Exception as e:

            st.error(f"Error: {str(e)}")
