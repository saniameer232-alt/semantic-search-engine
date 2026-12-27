
# 🔎 Semantic Search Engine

A Python-based Semantic Search Engine that retrieves relevant documents based on the meaning and context of user queries instead of exact keyword matching.

## 🚀 Live Demo

[Try Semantic Search Engine](https://semantic-search-engine-xu95onz27irfmnypscnemq.streamlit.app/)

## ✨ Features

- Meaning-based document search
- Natural language query support
- HuggingFace sentence embeddings
- FAISS similarity search
- LangChain document integration
- Adjustable number of search results
- Interactive Streamlit interface
- Search history and clear chat functionality

## 🛠️ Technologies Used

- Python
- Streamlit
- LangChain
- HuggingFace Sentence Transformers
- FAISS
- Semantic Embeddings

## 📂 Project Structure

semantic-search-engine/
│
├── app.py
├── search.py
├── requirements.txt
├── README.md
│
└── data/
    └── documents.txt

## ⚙️ Installation and Setup

### 1. Clone Repository

```bash
git clone https://github.com/saniameer232-alt/semantic-search-engine.git
```

### 2. Open Project Folder

```bash
cd semantic-search-engine
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run Application

```bash
streamlit run app.py
```

## 🔍 How It Works

1. Documents are loaded from the documents.txt file.
2. HuggingFace converts documents into numerical embeddings.
3. FAISS creates a vector index for similarity search.
4. Users enter natural language questions.
5. The engine retrieves the most relevant documents.
6. Results are displayed through the Streamlit interface.

## 🧪 Example Queries

- What is Artificial Intelligence?
- What is Natural Language Processing?
- What is Deep Learning?
- What is FAISS used for?
- How does Machine Learning work?

## 👩‍💻 Author

Sania Saeed Mir

MS Data Science

## 📌 Project Status

Successfully developed and deployed using Streamlit Community Cloud.
