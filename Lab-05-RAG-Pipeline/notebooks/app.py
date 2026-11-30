from pathlib import Path
import tempfile

import streamlit as st
from langchain_ollama import OllamaLLM

from rag_core import (
    answer,
    load_pdfs,
    make_embeddings,
    make_vector_store,
    retrieve,
    split_documents,
    translate_query,
    vector_store_directory,
)

PROJECT_DIR = Path(__file__).resolve().parent.parent


@st.cache_resource
def get_embeddings(mode):
    return make_embeddings(mode)


@st.cache_resource
def get_llm():
    return OllamaLLM(model="llama3.2:3b", temperature=0)


st.set_page_config(page_title="Multilingual University RAG", layout="wide")
st.title("Multilingual University Knowledge Assistant")

if "store" not in st.session_state:
    st.session_state.store = None
    st.session_state.built_mode = None
    st.session_state.messages = []

with st.sidebar:
    st.header("Documents")
    uploaded_files = st.file_uploader(
        "Upload one or more university PDFs",
        type=["pdf"],
        accept_multiple_files=True,
    )
    retrieval_mode = st.radio(
        "Retrieval mode",
        ["Baseline", "Multilingual", "Translated query"],
    )
    required_emb_mode = "Baseline" if retrieval_mode == "Baseline" else "Multilingual"
    top_k = st.slider("Retrieved chunks", 3, 10, 5)

    if st.button("Build knowledge base") and uploaded_files:
        with st.spinner("Indexing documents"):
            with tempfile.TemporaryDirectory() as temp_dir:
                pdf_paths = []
                for uploaded_file in uploaded_files:
                    pdf_path = Path(temp_dir) / uploaded_file.name
                    pdf_path.write_bytes(uploaded_file.getvalue())
                    pdf_paths.append(pdf_path)

                docs = load_pdfs(pdf_paths)
                chunks = split_documents(docs)
                embeddings = get_embeddings(required_emb_mode)
                store_name = f"chroma_{required_emb_mode.lower()}"

                st.session_state.store = make_vector_store(
                    chunks,
                    embeddings,
                    vector_store_directory(PROJECT_DIR, store_name),
                )
                st.session_state.built_mode = required_emb_mode
                st.session_state.document_count = len(docs)

        st.success(f"Indexed {st.session_state.document_count} PDF pages ({required_emb_mode})")

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

query = st.chat_input("Ask a question in English, Sinhala, or Tamil")

if query:
    if st.session_state.store is None:
        st.warning("Upload PDF documents and build the knowledge base first.")
    elif st.session_state.built_mode != required_emb_mode:
        st.warning(
            f"Knowledge base was built for {st.session_state.built_mode}. "
            f"Click 'Build knowledge base' to switch to {required_emb_mode}."
        )
    else:
        llm = get_llm()
        retrieval_query = query
        if retrieval_mode == "Translated query":
            retrieval_query = translate_query(query, llm)

        results = retrieve(st.session_state.store, retrieval_query, k=top_k)
        response = answer(query, results, llm)

        st.session_state.messages.append({"role": "user", "content": query})
        st.session_state.messages.append({"role": "assistant", "content": response})

        st.chat_message("user").write(query)
        st.chat_message("assistant").write(response)

        with st.expander("Retrieved evidence"):
            if retrieval_mode == "Translated query":
                st.caption(f"Translated query: {retrieval_query}")
            for doc, score in results:
                source = Path(doc.metadata.get("source", "Unknown")).name
                page = doc.metadata.get("page", 0) + 1
                st.markdown(f"**{source}, page {page}** (distance: {score:.4f})")
                st.write(doc.page_content)