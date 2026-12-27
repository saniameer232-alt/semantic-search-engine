
import streamlit as st
import hashlib
from pathlib import Path
from search import build_search_engine, search_documents

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Semantic Search AI",
    page_icon="🔎",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.stApp {
    background-color: #f4f7fb;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1100px;
}

.hero {
    background: linear-gradient(120deg, #123b68, #3978c5);
    padding: 30px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 34px;
    margin-bottom: 8px;
}

.hero p {
    color: #e6efff;
    font-size: 16px;
}

.result-card {
    background: white;
    border: 1px solid #dce5f0;
    border-radius: 13px;
    padding: 18px;
    margin-bottom: 12px;
    color: #263449;
}

.result-label {
    color: #2874c8;
    font-weight: bold;
    margin-bottom: 8px;
}

div.stButton > button {
    border-radius: 9px;
    min-height: 42px;
    font-weight: 600;
}

[data-testid="stSidebar"] {
    background-color: #eaf0f8;
}
</style>
""", unsafe_allow_html=True)


# ---------------- SESSION STATE ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "query" not in st.session_state:
    st.session_state.query = ""


def clear_chat():
    st.session_state.messages = []
    st.session_state.query = ""


# ---------------- LOAD SEARCH ENGINE ----------------
DOCUMENTS_PATH = Path(__file__).parent / "data" / "documents.txt"


@st.cache_resource
def load_engine(documents_version):
    return build_search_engine()


documents_version = hashlib.md5(
    DOCUMENTS_PATH.read_bytes()
).hexdigest()


# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.markdown("## 🔎 Search AI")
    st.caption("Your intelligent document finder")

    st.divider()

    st.markdown("### About")
    st.write(
        "Search documents by meaning instead of "
        "matching exact keywords."
    )

    st.markdown("### Features")
    st.write("📚 Document search")
    st.write("🧠 Semantic understanding")
    st.write("⚡ Fast similarity retrieval")
    st.write("💬 Search history")

    st.divider()

    st.button(
        "🗑️ Clear Chat",
        use_container_width=True,
        on_click=clear_chat
    )

    st.caption("Built with Python, LangChain and FAISS")


# ---------------- HEADER ----------------
st.markdown("""
<div class="hero">
    <h1>🔎 Semantic Search Engine</h1>
    <p>
        Find the information you need using meaning-based search.
        Ask a question and discover relevant documents instantly.
    </p>
</div>
""", unsafe_allow_html=True)


# ---------------- SEARCH SETTINGS ----------------
top_k = st.selectbox(
    "Number of results",
    options=[1, 2, 3, 4, 5],
    index=2
)

st.markdown("### 💬 Ask a Question")

st.text_input(
    "Enter your search query",
    placeholder="Example: How does AI learn from data?",
    key="query"
)

col1, col2 = st.columns([1, 1])

with col1:
    search_clicked = st.button(
        "🔍 Search Documents",
        type="primary",
        use_container_width=True
    )

with col2:
    st.button(
        "🧹 Clear Chat",
        use_container_width=True,
        on_click=clear_chat
    )


# ---------------- PERFORM SEARCH ----------------
if search_clicked:
    question = st.session_state.query.strip()

    if not question:
        st.warning("Please enter a question before searching.")

    else:
        try:
            with st.spinner("Searching relevant documents..."):
                vector_store = load_engine(documents_version)

                results = search_documents(
                    vector_store,
                    question,
                    k=top_k
                )

            st.session_state.messages.append({
                "question": question,
                "results": [
                    doc.page_content for doc in results
                ]
            })

        except Exception as error:
            st.error(f"Search failed: {error}")


# ---------------- SEARCH HISTORY ----------------
st.divider()
st.markdown("### 📄 Search Results")

if not st.session_state.messages:
    st.info(
        "Welcome! Enter a question above and click "
        "'Search Documents' to see relevant results."
    )

else:
    for item in reversed(st.session_state.messages):
        st.markdown(
            f"**🧑 Your Question:** {item['question']}"
        )

        for i, result in enumerate(item["results"], start=1):
            st.markdown(
                f"""
                <div class="result-card">
                    <div class="result-label">
                        📌 Result {i}
                    </div>
                    {result}
                </div>
                """,
                unsafe_allow_html=True
            )

        st.markdown("")
