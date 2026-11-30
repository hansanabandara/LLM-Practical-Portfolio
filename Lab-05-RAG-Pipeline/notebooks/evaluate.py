from pathlib import Path
import time

import matplotlib.pyplot as plt
import pandas as pd
from langchain_ollama import OllamaLLM

from rag_core import (
    answer,
    free_memory,
    load_pdfs,
    make_embeddings,
    make_vector_store,
    retrieve,
    split_documents,
    translate_query,
    vector_store_directory,
)


def relevant_rank(results, supporting_document):
    for rank, (doc, _) in enumerate(results, start=1):
        source = Path(doc.metadata.get("source", "")).name
        if supporting_document.lower() in source.lower():
            return rank
    return None


def eval_row(mode, test, results, latency, llm, translated_q=""):
    rank = relevant_rank(results, str(test["supporting_document"]))
    q = str(test["question"])
    return {
        "mode": mode,
        "language": test["language"],
        "question": q,
        "translated_query": translated_q,
        "recall_at_5": 1 if rank is not None else 0,
        "mrr": round(1 / rank, 4) if rank is not None else 0.0,
        "latency_seconds": round(latency, 4),
        "reference_answer": test["reference_answer"],
        "generated_answer": answer(q, results, llm),
        "answer_correctness": "",
    }


def run_evaluation(documents_dir="documents", dataset_path="evaluation/evaluation_dataset.csv"):
    project_dir = Path(__file__).resolve().parent.parent
    docs_path = project_dir / documents_dir
    eval_csv = project_dir / dataset_path

    pdf_paths = list(docs_path.glob("*.pdf"))
    if not pdf_paths:
        raise SystemExit("Place university PDF files in the documents/ folder.")
    if not eval_csv.exists():
        raise SystemExit(f"Evaluation dataset not found: {eval_csv}")

    dataset = pd.read_csv(eval_csv)
    docs = load_pdfs(pdf_paths)
    chunks = split_documents(docs)
    llm = OllamaLLM(model="llama3.2:3b", temperature=0)

    rows = []

    # 1. Baseline
    base_emb = make_embeddings("Baseline")
    base_store = make_vector_store(
        chunks,
        base_emb,
        vector_store_directory(project_dir, "chroma_baseline_eval"),
    )
    for _, test in dataset.iterrows():
        started = time.perf_counter()
        results = retrieve(base_store, str(test["question"]), k=5)
        latency = time.perf_counter() - started
        rows.append(eval_row("Baseline", test, results, latency, llm))
    del base_store, base_emb
    free_memory()

    # 2. Multilingual and Translated query (reuse the same multilingual vector store)
    multi_emb = make_embeddings("Multilingual")
    multi_store = make_vector_store(
        chunks,
        multi_emb,
        vector_store_directory(project_dir, "chroma_multilingual_eval"),
    )
    for _, test in dataset.iterrows():
        q = str(test["question"])

        started = time.perf_counter()
        results = retrieve(multi_store, q, k=5)
        latency = time.perf_counter() - started
        rows.append(eval_row("Multilingual", test, results, latency, llm))

        started = time.perf_counter()
        en_q = q if str(test["language"]).lower() == "english" else translate_query(q, llm)
        t_results = retrieve(multi_store, en_q, k=5)
        t_latency = time.perf_counter() - started
        rows.append(eval_row("Translated query", test, t_results, t_latency, llm, translated_q=en_q))

    del multi_store, multi_emb
    free_memory()

    output = pd.DataFrame(rows)
    output.to_csv(project_dir / "evaluation/results.csv", index=False)

    summary = output.groupby("mode")[["recall_at_5", "mrr", "latency_seconds"]].mean().round(4)
    print(summary.to_string())
    print("\nBy language:")
    print(output.groupby(["mode", "language"])[["recall_at_5", "mrr", "latency_seconds"]].mean().round(4).to_string())

    ax = summary[["recall_at_5", "mrr"]].plot(kind="bar", rot=0, figsize=(7, 4), ylim=(0, 1.05))
    ax.set_title("Retrieval Comparison by Mode")
    ax.set_ylabel("Score")
    plt.tight_layout()
    plt.savefig(project_dir / "evaluation/comparison.png", dpi=150)
    plt.close()


if __name__ == "__main__":
    run_evaluation()