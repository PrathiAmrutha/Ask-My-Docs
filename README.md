
# AskMyDocs – AI-Powered Document Research Assistant

AskMyDocs is a Retrieval-Augmented Generation (RAG) application that enables users to interact with PDF documents through natural language queries. Instead of manually searching through lengthy documents, users can upload PDFs and receive context-aware answers generated using relevant document content.

The application combines document processing, semantic search, vector embeddings, and Large Language Models (LLMs) to provide an interactive document question-answering experience.

## Key Features

- **PDF Upload:** Upload PDF documents for automated text extraction and processing.
- **Text Chunking:** Split extracted document content into smaller chunks for efficient retrieval.
- **Embedding Generation:** Convert text chunks into numerical vector representations.
- **Semantic Search:** Retrieve relevant document sections based on the meaning of user queries.
- **Context-Aware Responses:** Generate answers using retrieved document context with an LLM.
- **Interactive Interface:** Ask questions about uploaded documents through a simple Streamlit interface.

## Tech Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| LLM | Google Gemini API |
| Embedding Model | Sentence Transformers |
| Vector Search | FAISS |
| PDF Processing | PyPDF |
| Environment Management | Python Virtual Environment |

## Architecture

```text
          PDF Upload
               |
               v
       Text Extraction
               |
               v
         Text Chunking
               |
               v
      Embedding Generation
               |
               v
       FAISS Vector Index
               |
               v
        User Question
               |
               v
       Query Embedding
               |
               v
       Similarity Search
               |
               v
      Relevant Text Chunks
               |
               v
       Gemini LLM API
               |
               v
       Generated Answer
```

## How It Works

1. **Document Ingestion:** Users upload PDF documents through the application.
2. **Text Extraction:** Text is extracted from the uploaded PDF files.
3. **Chunking:** The extracted content is divided into smaller, manageable text segments.
4. **Vectorization:** An embedding model converts each chunk into a vector representation.
5. **Indexing:** FAISS stores the embeddings to enable efficient similarity-based retrieval.
6. **Query Processing:** The user's question is converted into an embedding.
7. **Context Retrieval:** FAISS identifies the most relevant document chunks using similarity search.
8. **Answer Generation:** Retrieved context and the user's question are passed to Gemini to generate a contextual response.

## Project Structure

```text
askMyDocs/
│
├── app.py                 # Main Streamlit application
├── requirements.txt       # Project dependencies
├── .gitignore             # Ignored files and directories
├── .env.example           # Environment variable template
│
├── uploads/               # Uploaded PDF documents
├── faiss_index/           # Generated vector index
│
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd askMyDocs
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your Google Gemini API key.

### 5. Run the Application

```bash
streamlit run app.py
```

The application will be available locally at:

```text
http://localhost:8501
```

## Future Enhancements

- Persistent chat history and conversation management.
- Multi-document question answering.
- Source citations with document and page references.
- Document summarization and key-point extraction.
- Hybrid retrieval combining semantic and keyword search.
- RAG evaluation using retrieval relevance and answer quality metrics.
- Cloud deployment for wider accessibility.

## Learning Outcomes

This project explores practical implementation of Retrieval-Augmented Generation and demonstrates the integration of:

- Document ingestion and preprocessing pipelines.
- Text embeddings and vector databases.
- Semantic similarity search.
- Context injection and LLM-based response generation.
- API integration and interactive AI application development.

---

**AskMyDocs** – Making document understanding faster through Retrieval-Augmented Generation.
