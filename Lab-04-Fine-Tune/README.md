# Lab 04: Fine-Tuning an LLM using LoRA/QLoRA

Supervised fine-tuning of `HuggingFaceTB/SmolLM2-360M-Instruct` on a 35-pair domain Q&A dataset for a fictional computer shop (TechNova PC Store) using PEFT LoRA and TRL `SFTTrainer` for PUSL3205 (Large Language Models and Generative AI).

## Objective

Check hardware and GPU availability, load a compact instruction-tuned causal language model, build a domain-specific Q&A dataset, attach LoRA adapters via PEFT, run supervised fine-tuning with `SFTTrainer`, and compare base vs fine-tuned outputs on seen and unseen questions.

## Requirements

Tested on an Intel Core i5-8400, 16 GB DDR4 RAM, AMD Radeon RX 9060 XT, running Windows 10 with WSL2 (Ubuntu 22.04, allocated 3 GB RAM and 2 GB swap). On GPU, the model is streamed directly to VRAM with `low_cpu_mem_usage=True` and `device_map={"": 0}`, and `dataloader_num_workers=0` avoids extra host RAM usage inside WSL2. Training uses 1 epoch, a batch size of 1, four gradient-accumulation steps, and `max_length=64` to keep per-step memory use down while maintaining an effective batch size of 4. Test generations are capped at 48 tokens. VRAM is separate from system RAM, so this setting does not increase WSL's RAM limit. Required Python packages are listed in `requirements.txt` (`transformers`, `datasets`, `peft`, `trl`, `accelerate`, `bitsandbytes`, `jupyter`, `ipykernel`) alongside `torch`.

## Setup and Running

### 1. Windows (CPU)

Below is the process to run this inside a virtual environment to keep the folder structure clean, though you can also open `notebooks/lab04_fine_tuning.ipynb` directly in VS Code or Jupyter if the packages are already installed globally.

Open PowerShell in `Lab-04-Fine-Tune/`:

```powershell
python -m venv .venv
Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install torch --index-url https://download.pytorch.org/whl/cpu
pip install -r requirements.txt
cd notebooks
jupyter notebook lab04_fine_tune.ipynb
```

### 1. WSL (GPU)

***before running the below command make sure you are in the correct directory and inside a WSL session, how to set up your WSL is in th main `README.md` file***

```bash
python3 -m venv .venv_gpu
source .venv_gpu/bin/activate
python -m pip install --upgrade pip
pip install --pre torch --index-url https://download.pytorch.org/whl/nightly/rocm7.2
pip install -r requirements.txt
export ROCPROFILER_REGISTER_ENABLED=0
export HSA_ENABLE_DXG_DETECTION=1
export TOKENIZERS_PARALLELISM=false
cd notebooks
jupyter notebook --no-browser lab04_fine_tune.ipynb
```

## Thoughts and Notes

I tried to run this on GPU but because of a bug in WSL the jupiter nb kernal hangs in the 6th cell so the results are from the CPU run with 10 epochs