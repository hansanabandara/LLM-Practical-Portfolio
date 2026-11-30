import gc
import os
from pathlib import Path

import torch
from langchain_chroma import Chroma
from langchain_community.document_loaders import PyMuPDFLoader
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import OllamaEmbeddings, OllamaLLM
from langchain_text_splitters import RecursiveCharacterTextSplitter

BASE_EMBEDDING = "qwen3-embedding:0.6b"
MULTILINGUAL_EMBEDDING = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"


def vector_store_directory(project_dir, store_name):
    # Keep SQLite/Chroma on the Linux filesystem in WSL2 to avoid DrvFs locking issues
    if os.environ.get("WSL_DISTRO_NAME"):
        return Path.home() / ".cache" / "pusl3205-rag" / store_name
    return Path(project_dir) / store_name


def free_memory():
    gc.collect()
    if torch.cuda.is_available():
        torch.cuda.empty_cache()


def load_pdfs(paths):
    documents = []
    for path in paths:
        loader = PyMuPDFLoader(str(path))
        documents.extend(loader.load())
    return documents


def split_documents(documents, chunk_size=900, chunk_overlap=150):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )
    return splitter.split_documents(documents)


def make_embeddings(mode):
    if mode == "Multilingual":
        device = "cuda" if torch.cuda.is_available() else "cpu"
        return HuggingFaceEmbeddings(
            model_name=MULTILINGUAL_EMBEDDING,
            model_kwargs={"device": device},
            encode_kwargs={
                "batch_size": 64 if device == "cuda" else 32,
                "normalize_embeddings": True,
            },
        )
    return OllamaEmbeddings(model=BASE_EMBEDDING)


def make_vector_store(chunks, embeddings, persist_directory):
    if not chunks:
        raise ValueError("No readable text chunks found in the provided PDFs.")

    directory = Path(persist_directory)
    directory.mkdir(parents=True, exist_ok=True)
    store = Chroma(
        embedding_function=embeddings,
        persist_directory=str(directory),
    )
    store.reset_collection()
    store.add_documents(chunks)
    return store


def translate_query(query, llm):
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "Translate the user's university question into clear English for document retrieval. "
            "Keep programme names and module codes unchanged. Return only the translated question.",
        ),
        ("human", "{query}"),
    ])
    return llm.invoke(prompt.format_messages(query=query)).strip()


def retrieve(store, query, k=5):
    return store.similarity_search_with_score(query, k=k)


def answer(query, results, llm):
    if not results:
        return "No relevant passages were found in the uploaded documents."

    context = "\n\n".join(
        f"[Source: {Path(doc.metadata.get('source', 'Unknown')).name}, "
        f"page {doc.metadata.get('page', 0) + 1}]\n{doc.page_content}"
        for doc, _ in results
    )

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "Answer the question using only the provided context. "
            "Reply in the language of the user's question if possible, or English if clearer. "
            "If the context does not contain the answer, say it is not available in the uploaded documents. "
            "Cite the source filename and page number for each main claim.",
        ),
        ("human", "Context:\n{context}\n\nQuestion:\n{query}"),
    ])
    return llm.invoke(prompt.format_messages(context=context, query=query)).strip()