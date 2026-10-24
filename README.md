# Semantic Search Engine Using LangChain

## Project Overview

This project is a Semantic Search Engine built with Python, LangChain, Hugging Face embeddings, and FAISS. It retrieves relevant documents based on the meaning of a user's query rather than relying only on exact keyword matches.

The project also includes a Streamlit web interface that allows users to enter questions, view relevant search results, and clear their search history.

## Features

- Semantic search based on text meaning
- Text embeddings using a Hugging Face sentence-transformer model
- Vector similarity search using FAISS
- Document retrieval through LangChain
- Interactive Streamlit web interface
- Adjustable number of search results
- Search history displayed in the interface
- Clear Chat functionality
- Local execution without an embedding API key

## Technologies Used

- Python
- LangChain
- Hugging Face Sentence Transformers
- FAISS
- Streamlit

## Project Structure

```text
semantic-search-engine/
├── data/
│   └── documents.txt
├── search.py
├── app.py
├── requirements.txt
├── README.md
└── venv/
```

## Requirements

- Python 3.10 or a compatible version supported by the installed dependencies
- Visual Studio Code or another Python editor
- Internet connection for the initial embedding model download

## Installation and Setup

### 1. Clone or Download the Project

Open the project folder in Visual Studio Code.

### 2. Create a Virtual Environment

```powershell
python -m venv venv
```

### 3. Activate the Virtual Environment

On Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

## How to Run the Project

### Option 1: Terminal-Based Search

Run:

```powershell
python search.py
```

Wait until the search engine is ready. Enter a question at the terminal prompt to retrieve relevant documents.

To stop the program, enter:

```text
exit
```

### Option 2: Streamlit Web Application

Run:

```powershell
python -m streamlit run app.py
```

Open the local URL displayed in the terminal.

Enter a question in the search box and click **Search Documents** to view relevant results. Use **Clear Chat** to clear the current search history.

## How It Works

1. Documents are loaded from `data/documents.txt`.
2. Each document is converted into a document object.
3. The Hugging Face embedding model converts document text into numerical vectors.
4. FAISS builds a vector index for similarity search.
5. The user's query is compared with indexed document vectors.
6. The most relevant documents are returned.
7. Streamlit displays the results through a web interface.

## Embedding Model

The project uses:

`sentence-transformers/all-MiniLM-L6-v2`

This model generates text embeddings that help represent semantic relationships between sentences.

## Sample Queries

- How does AI learn from data?
- Find information about searching by meaning.
- What helps developers build language model applications?
- Which library searches numerical vectors efficiently?

## Current Limitations

- The sample dataset contains plain text documents.
- Documents are indexed again when the search engine is initialized.
- Search results depend on the quality and content of the available documents.
- The project retrieves relevant documents but does not generate AI answers using an LLM.
- PDF ingestion and persistent vector storage are not currently implemented.

## Future Improvements

- Add PDF document upload and text extraction.
- Split long documents into smaller chunks.
- Save and reload the FAISS index.
- Add Retrieval-Augmented Generation (RAG).
- Improve retrieval quality with evaluation and additional datasets.

## Conclusion

This project demonstrates how semantic search can be implemented using embeddings, LangChain, and FAISS. The Streamlit interface makes it easier to search documents and explore meaning-based retrieval interactively.