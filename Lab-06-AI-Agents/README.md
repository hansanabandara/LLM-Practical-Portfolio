# Lab 06: Building a Tool-Using AI Agent with Ollama

Tool-calling AI agents built with LangChain, local Ollama models (`llama3.2:3b` and `qwen3-embedding:0.6b`), SQLite memory, ChromaDB RAG, Google Calendar OAuth, and n8n workflow automation for PUSL3205 (Large Language Models and Generative AI).

## Objective

Implement an agent execution loop in Python using local LLMs, expand it with OS and file-system tools, add short-term and SQLite long-term memory, connect the Lab 5 university RAG pipeline, integrate Google Calendar via OAuth 2.0, and orchestrate a low-code agent workflow in n8n.

## Requirements

Tested on an Intel Core i5-8400, 16 GB DDR4 RAM, AMD Radeon RX 9060 XT, running Windows 10 with WSL2 (Ubuntu 22.04, 3 GB RAM / 2 GB swap). Ollama handles LLM inference locally on port `11434`, keeping Python memory usage minimal.

Windows GUI automation (`pyautogui`, `pygetwindow` controlling `calc.exe` and `notepad.exe`) requires running the notebook natively on Windows. Required Python packages are listed in `requirements.txt`. Docker Desktop is required for Part E (n8n), and a Google Cloud Desktop OAuth `credentials.json` file is needed for Part D and Part E.

Before running the notebook, confirm the Lab 5 models are available in Ollama:

```powershell
ollama list
ollama pull llama3.2:3b
ollama pull qwen3-embedding:0.6b