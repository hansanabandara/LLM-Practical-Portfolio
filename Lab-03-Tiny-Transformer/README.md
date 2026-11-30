# Lab 03: Developing a Tiny Transformer Language Model

Character-level decoder-only Transformer trained from scratch on a subset of `roneneldan/TinyStories` for next-token prediction in PUSL3205 (Large Language Models and Generative AI).

## Objective

Implement the core Transformer blocks in PyTorch (token and positional embeddings, causal multi-head self-attention, feed-forward layers, residual connections, and layer normalization), train on short stories, evaluate with validation loss and perplexity, and compare model hyperparameters.

## Requirements

Tested on an Intel Core i5-8400, 16 GB DDR4 RAM, AMD Radeon RX 9060 XT, running Windows 10 with WSL2 (Ubuntu 22.04). Training runs faster on GPU, though the subset size (`1,500` stories, `block_size=64`) is kept small enough to finish on a desktop CPU in under a minute. Required Python packages are listed in `requirements.txt` (`datasets`, `numpy`, `pandas`, `matplotlib`, `jupyter`, `ipykernel`) alongside `torch`.

## Setup and Running

### 1. Windows (CPU)

***Below is the process to run this inside a virtual environment to keep the folder structure clean, though you can also open `notebooks/lab03_tiny_transformer.ipynb` directly in VS Code or Jupyter if the packages are already installed globally.***

Open PowerShell in `Lab-03-Tiny-Transformer/`:

```powershell
python -m venv .venv
Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process # To allow scripts to run on powershell
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip # need to run this because this is a new venv
pip install torch --index-url https://download.pytorch.org/whl/cpu
pip install -r requirements.txt
cd notebooks
jupyter notebook lab03_tiny_transformer.ipynb
```

### 1. WSL (GPU)

***before running the below command make sure you are in the correct directory and inside a WSL session, how to set up your WSL is in th main `README.md` file***

```bash
python3 -m venv .venv_gpu
source .venv_gpu/bin/activate
python -m pip install --upgrade pip
pip install --pre torch --index-url https://download.pytorch.org/whl/nightly/rocm7.2
export ROCPROFILER_REGISTER_ENABLED=0
export HSA_ENABLE_DXG_DETECTION=1
cd notebooks
jupyter notebook --no-browser lab03_tiny_transformer.ipynb # --no-browser is to stop auto opening the browser to prevent the browser opening inside the terminal if a viable browser fround in wsl
```

## Thoughts and Notes

I ran this project on both GPU and CPU both time I took screenshots and if there were any differences in outputs decided the name them to differentiate them using (cpu) or (gpu)
There where lot of difference in output though actual difference between GPU and CPU are only the speed which is shown in the images named `runtime` other differences mainly cause by different training attempts and number of training the model went trough because I double the number of epochs that was done by the CPU(6 epochs) run in the GPU(12 epochs) run
***The model and the loss curve image is from the GPU run with 12 epochs***