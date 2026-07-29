import streamlit as st
import tempfile
import sys
import os

# Add project root to Python path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

# -----------------------------
# Import Project Modules
# -----------------------------
from loaders.pdf_loader import load_pdf
from chunking.text_splitter import split_text
from embeddings.embedding_model import generate_embeddings, model
from vector_store.faiss_store import create_faiss_index
from retriever.retriever import retrieve_chunks
from chains.qa_chain import generate_answer

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="AI Document Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Document Assistant")
st.write("Upload a PDF and ask questions about its content.")

# -----------------------------
# Session State
# -----------------------------
if "index" not in st.session_state:
    st.session_state.index = None

if "chunks" not in st.session_state:
    st.session_state.chunks = None

if "pdf_processed" not in st.session_state:
    st.session_state.pdf_processed = False

# -----------------------------
# PDF Upload
# -----------------------------
uploaded_file = st.file_uploader(
    "Upload your PDF",
    type=["pdf"]
)

# -----------------------------
# Process Uploaded PDF
# -----------------------------
if uploaded_file is not None and not st.session_state.pdf_processed:

    st.success(f"{uploaded_file.name} uploaded successfully!")

    with st.spinner("Processing PDF..."):

        # Save uploaded file temporarily
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp_file:
            temp_file.write(uploaded_file.getbuffer())
            temp_pdf_path = temp_file.name

        # Load PDF
        text = load_pdf(temp_pdf_path)

        # Split into chunks
        chunks = split_text(text)

        # Generate embeddings
        embeddings = generate_embeddings(chunks)

        # Create FAISS index
        index = create_faiss_index(embeddings)

        # Store in session state
        st.session_state.index = index
        st.session_state.chunks = chunks
        st.session_state.pdf_processed = True

    st.success("✅ PDF processed successfully!")

# -----------------------------
# Ask Question
# -----------------------------
if st.session_state.pdf_processed:

    st.divider()

    question = st.text_input(
        "Ask a question about the uploaded PDF"
    )

    if st.button("Ask"):

        if question.strip() == "":
            st.warning("Please enter a question.")

        else:

            with st.spinner("Generating answer..."):

                # Generate query embedding
                question_embedding = model.encode(question)

                # Retrieve relevant chunks
                retrieved_chunks = retrieve_chunks(
                    st.session_state.index,
                    question_embedding,
                    st.session_state.chunks
                )

                # Convert list into context
                context = "\n".join(retrieved_chunks)

                # Generate answer
                answer = generate_answer(
                    context,
                    question
                )

            st.subheader("Answer")

            st.write(answer)

            with st.expander("Retrieved Context"):

                for i, chunk in enumerate(retrieved_chunks, start=1):
                    st.markdown(f"### Chunk {i}")
                    st.write(chunk)