# Lab 06: Building a Tool-Using AI Agent with Ollama

Tool-calling AI agents built with LangChain, local Ollama models (`llama3.2:3b` and `qwen3-embedding:0.6b`), SQLite memory, ChromaDB RAG, Google Calendar OAuth, and n8n workflow automation in PUSL3205 (Large Language Models and Generative AI).

## Objective

Implement a tool-calling agent loop in Python using `llama3.2:3b`, expand it with desktop and file-system tools, add short-term and SQLite long-term memory, connect the Lab 5 university RAG retriever, integrate Google Calendar via OAuth 2.0, and rebuild a calendar agent visually in n8n using Docker.

## Requirements

Tested on an Intel Core i5-8400, 16 GB DDR4 RAM, AMD Radeon RX 9060 XT, running Windows 10 with WSL2 (Ubuntu 22.04, 3 GB RAM / 2 GB swap). Ollama runs locally on port `11434`, keeping Python RAM usage low.

Windows GUI automation (`pyautogui`, `pygetwindow` controlling `calc.exe` and `notepad.exe`) requires running `notebooks/lab06_ai_agents.ipynb` natively on Windows. Required Python packages are listed in `requirements.txt`. You also need:
- `llama3.2:3b` and `qwen3-embedding:0.6b` pulled in Ollama (from Lab 5)
- `chroma_db/` (or `data/handbook.pdf`) copied from Lab 5 into `notebooks/` for Part C
- `credentials.json` from Google Cloud Console (OAuth Desktop Client) in `notebooks/` for Part D
- Docker Desktop installed for Part E (n8n)

Verify your Ollama models first:

```powershell
ollama list
ollama pull llama3.2:3b
ollama pull qwen3-embedding:0.6b
```

## Setup and Running

### 1. Windows (CPU / Native GUI)

You can run this inside a virtual environment to keep the folder clean, or open `notebooks/lab06_ai_agents.ipynb` directly in VS Code or Jupyter if the packages are already installed globally.

Open PowerShell in `Lab-06-AI-Agents/`:

```powershell
python -m venv .venv
Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process # To allow scripts to run on powershell
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install jupyter
pip install torch --index-url https://download.pytorch.org/whl/cpu
pip install -r requirements.txt
cd notebooks
jupyter notebook lab06_ai_agents.ipynb
```

### 2. WSL2 (GPU)

Before running the commands below, make sure you are in `Lab-06-AI-Agents/` inside a WSL session (how to set up WSL and ROCm is in the main `README.md` file). Note that `open_calculator` and `open_notepad` require Windows Python to drive Windows apps; the memory, RAG, and Google Calendar sections run fine in WSL2.

```bash
python3 -m venv .venv_gpu
source .venv_gpu/bin/activate
python -m pip install --upgrade pip
pip install --pre torch --index-url https://download.pytorch.org/whl/nightly/rocm7.2
pip install -r requirements.txt
export ROCPROFILER_REGISTER_ENABLED=0
export HSA_ENABLE_DXG_DETECTION=1
cd notebooks
jupyter notebook --no-browser lab06_ai_agents.ipynb
```

## Tasks Covered

- **Part A (Calculator Agent):** Built the `run_agent` tool-calling loop with `ChatOllama(model="llama3.2:3b", temperature=0)` and `open_calculator` using `pyautogui` and `pygetwindow`.
- **Exercise (Multiple Tools):** Expanded the agent with `get_datetime`, `open_notepad`, `search_files`, `create_file`, and `get_system_info`, then tested all six queries from the lab sheet.
- **Part B (Memory Agent):** Added short-term conversation history and an SQLite database (`agent_memory.db`) with `search_memory` so facts like the user's name persist across turns.
- **Part C (RAG-Powered Agent):** Connected the Lab 5 ChromaDB vector store (`qwen3-embedding:0.6b`) as `search_university_knowledge` alongside the calculator and memory tools.
- **Part D (Google Calendar Agent):** Configured Google Cloud OAuth 2.0 (`credentials.json` / `token.json`) and added `check_today_schedule` and `create_calendar_event`.
- **Part E (n8n in Docker):** Started n8n locally via Docker and wired an `AI Agent` node to `Ollama Chat Model`, `Simple Memory`, and Google Calendar (`Get Many` and `Create` event tools).

### Part E: n8n Docker Commands

```powershell
docker volume create n8n_data
docker run -d --name n8n --restart unless-stopped -p 5678:5678 -e GENERIC_TIMEZONE=Asia/Colombo -e TZ=Asia/Colombo -e N8N_ENFORCE_SETTINGS_FILE_PERMISSIONS=true -v n8n_data:/home/node/.n8n docker.n8n.io/n8nio/n8n
```

Open `http://localhost:5678/` after the container starts, set the Ollama Chat Model Base URL to `http://host.docker.internal:11434`, and connect your Google Calendar Web OAuth client (with redirect URI `http://localhost:5678/rest/oauth2-credential/callback`). If Docker cannot reach Ollama, enable "Expose Ollama to the network" in Ollama settings or set `OLLAMA_HOST=0.0.0.0`.

## Intelligent University Assistant (Planning Exercise)

Extending the n8n workflow into a full university assistant involves routing user chat messages through an AI Agent that pulls handbook answers from a RAG endpoint, checks Google Calendar availability before asking approval to create events, updates student records via Google Sheets, generates forms with Google Docs, and sends Gmail notifications. The same trigger-agent-tool pattern also applies to scheduled automation ideas such as weather alerts, GitHub activity digests, currency monitoring, multi-agent university routing, and automated research paper tracking.

## Results and Evidence

Screenshots from each stage are saved in `screenshots/`, covering `ollama list`, Windows Calculator and Notepad automation, multi-tool query runs, SQLite memory recall, RAG retrieval output, Google Cloud OAuth setup and calendar responses, and the running n8n Docker workflow. Exported n8n workflow JSON (with no raw secrets) is saved alongside the lab files.

## Thoughts and Notes

Running a small 3B model (`llama3.2:3b`) as a tool-calling agent exposed several edge cases during testing:

- On Query 4 (`search_files`), `llama3.2:3b` nested the tool arguments inside a `parameters` dictionary instead of passing `directory` and `pattern` at the top level, which caused a Pydantic `ValidationError`. Unwrapping nested `parameters` or `arguments` keys inside `run_agent` and catching tool exceptions into a `ToolMessage` stopped the agent loop from crashing.
- On Part D, calling `run_agent` without a system prompt caused the model to reply that it lacked access to my calendar even right after `check_today_schedule` returned `No events scheduled for today.`. Adding an explicit system prompt with today's date and timezone (`+05:30`) fixed the refusal.
- Automating Windows 10 `calc.exe` with `pyautogui` took a couple of adjustments. `calc.exe` launches as a UWP app slowly and leaves hidden frames behind, so filtering `gw.getWindowsWithTitle("Calculator")` by `w.visible and w.width > 100` was necessary. Clicking the center of the window also accidentally pressed the divide button (`÷`) because the History panel shifts the keypad to the left, turning `7*4=` into `0 ÷ 7 = 0` and `0 × 4 = 0`. Clicking the title bar `(win.left + 120, win.top + 15)` and sending `esc` before typing fixed it cleanly.

Overall, the lab showed how much reliability depends on defensive tool wrappers, clear system instructions, and careful handling of external state and credentials (`credentials.json`, `token.json`, and `.db` files kept out of Git via `.gitignore`).