# Final Reflection - PUSL3205

Across the six labs in PUSL3205, I went from building basic Bag-of-Words classifiers to training a small Transformer, fine-tuning models with LoRA/QLoRA, setting up RAG pipelines, and wiring local LLMs into real tools and n8n workflows. The biggest takeaway for me was how much work happens outside the model itself: data prep, retrieval quality, prompts, memory limits, and error handling usually decide whether something actually works.

## Lab 1: Traditional Sentiment Classification

Starting with Bag-of-Words and traditional classifiers on review text was a good reminder not to jump straight to an LLM for every text problem. Cleaning the data, splitting it properly, and building a vocabulary gave a fast baseline that worked well for clear positive or negative words. Where it fell short was word order, negation, and context. It also pushed me to look past a single accuracy number and check false positives and false negatives on text the model had not seen during training.

## Lab 2: Using an LLM as a Product-Design Partner

Using an LLM to brainstorm a student-facing product felt easy at first, until it started filling in gaps with confident guesses about what users wanted or what was technically realistic. Getting useful ideas out of it meant giving clear constraints, defining the audience, and pushing back on weak suggestions instead of accepting the first draft. It worked well as a sounding board, though decisions on scope, privacy, and priorities still had to come from us.

## Lab 3: Building a Tiny Transformer

Implementing a character-level decoder-only Transformer from scratch in PyTorch made the theory click much better than reading diagrams. Writing the token and positional embeddings, causal mask, multi-head attention, residual connections, and layer norm myself forced me to match every tensor shape before anything would run. Watching loss and perplexity drop on TinyStories showed how much compute even a small language model needs.

Running this on my hardware made that trade-off obvious. Training on the Intel i5-8400 CPU was noticeably slower than running on my AMD RX 9060 XT through WSL2 and ROCm, and keeping batch sizes small mattered because WSL only had 3 GB of RAM and 2 GB of swap. Different random seeds and epoch counts also changed the generated text quite a bit, so debugging meant checking both the math and the environment setup.

## Lab 4: LoRA and QLoRA Fine-Tuning

Lab 4 moved from building from scratch to adapting an existing instruction-tuned model using PEFT and TRL. Updating only small low-rank adapter weights instead of the full model made fine-tuning realistic on local hardware, as long as the dataset format stayed consistent and I kept an eye on quantization and memory limits.

The tricky part was checking whether the fine-tuned model actually learned the domain Q&A behavior or just sounded better because of how I phrased the test prompts. Testing on questions outside the training set helped separate real adaptation from memorization. It also clarified when each approach makes sense: prompting works for general instructions, RAG is better when facts change, and LoRA/QLoRA fits when you want consistent style or narrow domain behavior.

## Lab 5: Retrieval-Augmented Generation

Connecting LangChain, ChromaDB, Ollama embeddings, and Streamlit to university PDFs showed me that RAG quality lives or dies at the retrieval step. Even a decent local model gives wrong or vague answers if PDF text extraction breaks tables, chunks cut mid-section, or top-k retrieval pulls the wrong page.

Evaluating baseline RAG against improved setups and multilingual queries made it clear that fluent wording can easily hide bad grounding. Showing source documents and page references alongside answers helped verify what the model was actually reading instead of trusting its tone.

## Lab 6: Tool-Using Agents and n8n

Building the tool-calling loop in Python and then rebuilding a calendar workflow visually in n8n via Docker tied together most of the module. Getting a small 3B model (`llama3.2:3b`) to call tools reliably took more defensive code than I expected:

- On multi-argument tools like file search, the model sometimes nested arguments inside a `parameters` dictionary, triggering Pydantic validation errors until I unwrapped them in `run_agent` and returned tool errors back to the model instead of crashing.
- On Google Calendar, omitting a clear system prompt caused the model to claim it had no access to my schedule even right after `check_today_schedule` returned a valid result.
- Automating Windows Calculator with `pyautogui` and `pygetwindow` failed at first because Windows 10 UWP `calc.exe` opens slowly and leaves hidden frames behind; clicking the center of the window also hit the divide button because of the History panel layout. Focusing the title bar and sending `Escape` before typing fixed it.

Adding SQLite memory also raised a practical question around what should actually be saved, since storing everything indiscriminately can pollute future prompts or hold sensitive details longer than needed.

## Matching the Approach to the Problem

Looking back across all six labs, the main skill I picked up is choosing the simplest setup that fits the problem and hardware:

- Traditional ML when a fast, lightweight classifier already covers the task.
- Structured prompting when exploring ideas or formatting text without custom training.
- LoRA/QLoRA when you need to steer a small model's behavior or domain style on limited VRAM.
- RAG when answers must stay grounded in external documents you can update anytime.
- Agents only when a task genuinely needs multi-step tool calls, memory, or external APIs.

Working within 16 GB of system RAM (and 3 GB inside WSL2) also forced good habits around offloading inference to Ollama, watching memory usage, and testing small models carefully rather than assuming they behave like large cloud APIs.

## Security and Responsible Use

Once an LLM can read calendars, write files, or query databases, small mistakes carry real consequences. Keeping `credentials.json`, `token.json`, and SQLite files out of Git with `.gitignore`, blurring client secrets in screenshots, and requiring user confirmation before creating calendar events or modifying records are basic safeguards rather than extras. Even with RAG, retrieved chunks can be outdated or misread by the model, so source citations and human review still matter before acting on an output.

## Closing Thoughts

These six labs gave me a realistic view of what goes into building LLM systems from end to end. Beyond learning the architectures and libraries, debugging shape mismatches, ROCm setup quirks, nested JSON tool calls, and flaky GUI automation made me much more careful about validating inputs, handling failures cleanly, and testing under real hardware limits.