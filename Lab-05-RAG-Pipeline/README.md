# Lab 05: Multilingual RAG for a University Knowledge Assistant

This PUSL3205 practical implements and evaluates a multilingual Retrieval-Augmented Generation application using Python, LangChain, ChromaDB, Ollama, and Streamlit. It addresses the limitations of English-centric dense retrieval by comparing a baseline embedding model against a multilingual embedding model and translated-query retrieval.

## Objective

Build a RAG application that reads multiple university PDFs, accepts English, Sinhala, and Tamil questions, returns document-grounded answers, and compares baseline retrieval with multilingual and cross-lingual retrieval.

## Group 5: Multilingual University RAG

The application compares three retrieval modes:

- Baseline: Qwen3 Embedding 0.6B with the original query.
- Multilingual: `paraphrase-multilingual-MiniLM-L12-v2` with the original query.
- Translated query: query translation to English using Llama 3.2 3B followed by multilingual retrieval.

The evidence panel shows the retrieved chunk text, source PDF filename, page number, and similarity distance.

```mermaid
flowchart LR
    U[User question] --> M{Retrieval mode}
    M -->|Baseline| BE[Qwen3 embedding]
    M -->|Multilingual| ME[Multilingual embedding]
    M -->|Translated query| T[Llama query translation]
    T --> ME
    BE --> VSB[ChromaDB Baseline]
    ME --> VSM[ChromaDB Multilingual]
    P[Uploaded PDFs] --> L[PDF loader]
    L --> C[Chunking]
    C --> VSB
    C --> VSM
    VSB --> R[Top-k retrieval]
    VSM --> R
    R --> A[Llama 3.2 3B]
    A --> E[Answer and citations]
```

## Requirements

Tested on an Intel Core i5-8400, 16 GB DDR4 RAM, AMD Radeon RX 9060 XT, running Windows 10 (with WSL2 Ubuntu 22.04 allocated 3 GB RAM and 2 GB swap). Ollama serves `llama3.2:3b` and `qwen3-embedding:0.6b`. Python dependencies are listed in `requirements.txt` alongside `torch`.

## Setup and Running

### 1. Windows (CPU)

Open PowerShell in `Lab-05-RAG-Pipeline/`:

```powershell
py -3.12 -m venv .venv
Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install torch --index-url https://download.pytorch.org/whl/cpu
pip install -r requirements.txt
```

Make sure Ollama is running (`ollama serve` if using the portable zip), then pull both required models:

```powershell
ollama pull llama3.2:3b
ollama pull qwen3-embedding:0.6b
```

Run the Streamlit app or Jupyter notebook:

```powershell
cd notebooks
streamlit run app.py
```

```powershell
cd notebooks
jupyter notebook lab05_multilingual_rag.ipynb
```

### 2. WSL2 (GPU)

Make sure you are inside a WSL2 session in `Lab-05-RAG-Pipeline/`. Refer to the root `README.md` for the WSL2 AMD ROCm driver setup.

```bash
python3 -m venv .venv_gpu
source .venv_gpu/bin/activate
python -m pip install --upgrade pip
pip install --pre torch --index-url https://download.pytorch.org/whl/nightly/rocm7.2
pip install -r requirements.txt
export ROCPROFILER_REGISTER_ENABLED=0
export HSA_ENABLE_DXG_DETECTION=1
cd notebooks
jupyter notebook --no-browser lab05_multilingual_rag.ipynb
```

Note: Running both `paraphrase-multilingual-MiniLM-L12-v2` and Ollama (`llama3.2:3b`) together inside a 3 GB WSL2 instance can exhaust memory, so the final evaluation and Streamlit runs were completed on Windows.

## Test PDFs and Questions

Create a `documents/` folder in `Lab-05-RAG-Pipeline/` and place your university PDFs inside it (or upload them through the Streamlit sidebar). Example queries across the three languages:

- English: `What is the submission deadline for PUSL3205 C1 Coursework and P1 Practical?`
- Sinhala: `PUSL3205 C1 Coursework සහ P1 Practical භාරදීමේ අවසාන දිනය සහ වේලාව කුමක්ද?`
- Tamil: `PUSL3205 C1 Coursework மற்றும் P1 Practical சமர்ப்பிப்பதற்கான கடைசி தேதி மற்றும் நேரம் என்ன?`

## Evaluation

Place the university PDFs in `documents/` and verify `evaluation/evaluation_dataset.csv` has columns `language`, `question`, `reference_answer`, and `supporting_document`, then run:

```powershell
cd notebooks
python evaluate.py
```

This evaluates `Baseline`, `Multilingual`, and `Translated query`, writes per-question scores and generated answers to `evaluation/results.csv`, prints summary Recall@5, MRR, and latency tables, and saves a comparison bar chart to `evaluation/comparison.png`. Fill in `answer_correctness` manually against the verified reference answers.

## Results and Evidence

Experimental results are recorded in `evaluation/results.csv` and plotted in `evaluation/comparison.png`. Screenshots of the Ollama model list, PDF indexing, English/Sinhala/Tamil queries, retrieved evidence panel, and evaluation output are stored in `screenshots/`.

## Thoughts and Notes

- This project was mainly run on Windows (with PyTorch embeddings on CPU in `.venv` and Ollama using the AMD RX 9060 XT via the Windows ROCm package) because WSL2's 3 GB RAM limit caused out-of-memory kernel crashes when loading both the embedding model and `llama3.2:3b`.
- `evaluate.py` was run using `Lab sheet 5.pdf` and `PUSL3205 Enchanced Assessment Brief 26-27.pdf` inside the `documents/` folder.
- The Streamlit chatbot was fed the same two PDFs (`Lab sheet 5.pdf` and `PUSL3205 Enchanced Assessment Brief 26-27.pdf`) and tested with one question in each language (English, Sinhala, and Tamil) in order.

## Learning Outcomes

- Implemented and compared dense English retrieval, multilingual sentence-transformer embeddings, and LLM-assisted query translation in a unified RAG pipeline.
- Evaluated cross-lingual retrieval quality and latency trade-offs across English, Sinhala, and Tamil using Recall@5, MRR, and grounded answer inspection.

## Results and Evidence

Evaluation on the 15-question dataset (`Lab sheet 5.pdf` and `PUSL3205 Enchanced Assessment Brief 26-27.pdf`) produced the following retrieval results (`evaluation/results.csv` and `evaluation/comparison.png`):

| Mode             | Recall@5 |  MRR   | Avg Latency (s) |
| Baseline         | 1.0000   | 1.0000 | 0.0302          |
| Multilingual     | 0.9333   | 0.8889 | 0.0725          |
| Translated query | 0.9333   | 0.9000 | 0.4217          |

By language, `Baseline` achieved 1.0000 document-level MRR across English, Sinhala, and Tamil, while `Multilingual` scored 1.0000 (English), 0.8000 (Sinhala), and 0.8667 (Tamil), and `Translated query` improved Tamil MRR to 0.9000 at the cost of higher latency (0.58-0.66 s for non-English queries). However, notebook inspection showed `Multilingual` ranked the exact answer page (Page 2) first for all three languages, whereas `Baseline` ranked Page 12 first for Sinhala and Tamil.