# Lab 01: Sentiment Analysis Using Traditional Machine Learning

Basic NLP preprocessing, Bag of Words feature extraction, and binary sentiment classification on Amazon product reviews for PUSL3205 (Large Language Models and Generative AI).

## Objective

Practice text cleaning, exploratory text analysis, Bag of Words (BOW) vectorization, and supervised classification with Logistic Regression and linear SVM on the UCI `amazon_cells_labelled.txt` dataset (1,000 labelled reviews: 500 positive, 500 negative).

## Requirements

Tested on an Intel Core i5-8400, 16 GB DDR4 RAM, AMD Radeon RX 9060 XT, running Windows 10 with WSL2 (Ubuntu 22.04). Any 64-bit CPU with 4 GB+ RAM is enough for this lab, and Python 3.10 to 3.12 works cleanly with all packages in `requirements.txt` (`pandas`, `numpy`, `nltk`, `scikit-learn`, `matplotlib`, `seaborn`, `jupyter`, `ipykernel`).

## Setup and Running

Make sure `amazon_cells_labelled.txt` is placed inside `notebook/` alongside `lab01_sentiment_analysis.ipynb`.

### 1. Windows (CPU)

*** below is the process of how to run this in virtual envirenment to keep the file stucter clean but for this project you dont need to do this, you can open the nb file in the vs code or jupiternb ***

Open PowerShell in `Lab-01-Machine-Learning/`:

```powershell
python -m venv .venv
Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process # To allow scripts to run on powershell
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip # need to run this because this is a new venv 
pip install jupyter
pip install -r requirements.txt
cd notebook
jupyter notebook lab01_sentiment_analysis.ipynb
```
*** this was only tested on windows powershell becasuse of the gpu is not required for this *** 