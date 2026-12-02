import streamlit as st
from pypdf import PdfReader
from google import genai
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
import os
import faiss
import numpy as np

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def create_chunks(text, chunk_size, overlap):
    words = text.split()
    chunks = []

    start = 0

    while start < len(words):
        end = start + chunk_size
        chunk = " ".join(words[start:end])
        chunks.append(chunk)
        start += chunk_size - overlap

    return chunks

def retrieve_chunks(question, chunks, embedding_model, index, top_k=2):
    # Convert question into an embedding
    question_embedding = embedding_model.encode(
        [question],
        convert_to_numpy=True
    )

    # FAISS expects float32 vectors
    question_embedding = question_embedding.astype("float32")

    # Search for the top 3 closest vectors
    distances, indices = index.search(
        question_embedding,
        top_k
    )

    # Get the corresponding text chunks
    relevant_chunks = []
    for i in indices[0]:
        if i != -1:
            relevant_chunks.append(chunks[i])

    return relevant_chunks

@st.cache_resource
def load_embedding_model():
    return SentenceTransformer(
        "sentence-transformers/all-MiniLM-L6-v2"
    )

embedding_model = load_embedding_model()

if "chunks" not in st.session_state:
    st.session_state.chunks = None

if "index" not in st.session_state:
    st.session_state.index = None

if "file_id" not in st.session_state:
    st.session_state.file_id = None

st.title("AskMyDocs - AI Assistant")

# 1. Upload PDF
uploaded_file = st.file_uploader(
    "Upload your PDF document",
    type=["pdf"]
)

# 2. Extract text from PDF
document_text = ""

if uploaded_file is not None:

    file_id = (
        uploaded_file.name,
        uploaded_file.size,
        uploaded_file.getvalue()
    )

    if file_id != st.session_state.file_id:
        st.info("New document detected. Processing...")
        reader = PdfReader(uploaded_file)
        document_text = ""

        for page_number, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""
            document_text += f"\n[Page {page_number}]\n{text}"

        chunks = create_chunks(
            document_text,
            chunk_size=150,
            overlap=30
        )

        embeddings = embedding_model.encode(
            chunks,
            convert_to_numpy=True
        )

        embeddings = embeddings.astype("float32")
        dimension = embeddings.shape[1]
        index = faiss.IndexFlatL2(dimension)
        index.add(embeddings)

        # Store processed data
        st.session_state.chunks = chunks
        st.session_state.index = index
        st.session_state.file_id = file_id

        st.success("Document processed successfully!")

    else:

        st.success("Using previously processed document.")

# 3. Ask a question
question = st.text_input(
    "Ask a question about your document"
)

# 4. Prepare the RAG prompt (not sent to Gemini yet)
if st.button("Submit"):

    if st.session_state.index is None:
        st.warning("Please upload a PDF first.")

    elif not question:
        st.warning("Please enter a question.")

    else:

        relevant_chunks = retrieve_chunks(
            question,
            st.session_state.chunks,
            embedding_model,
            st.session_state.index,
        )

        # Combine retrieved chunks into one context
        context = "\n\n".join(relevant_chunks)

        # Prepare the final RAG prompt
        rag_prompt = f"""
        You are an assistant that answers questions based on documents.

        Use ONLY the context provided below to answer the question.

        If the answer is not available in the context,
        clearly say that the document does not contain the answer.

        Context:
        {context}

        Question:
        {question}

        Answer:
        """

        # Send prompt to Gemini
        try:
            response = client.models.generate_content(
                model="gemini-4-hydrogen",
                contents=rag_prompt
            )

            st.subheader("Answer")
            st.write(response.text)

        except Exception as e:
            st.error(f"Unable to generate answer: {e}")