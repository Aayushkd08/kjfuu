# AI Spam Detector (Explainable Colab Script)

A standalone Python script for SMS and message spam classification using **TF-IDF (1–2 n-grams, 5,000 max features)** and **Multinomial Naive Bayes** over deduplicated Kaggle SMS and email spam datasets.

## Repository Structure

- `spam_detector.py` — Your exact Colab/Python script (untouched logic, ANSI color-coded terminal output, large HTML verdict banner in IPython/Colab, sample sentence tests, and interactive tester).
- `requirements.txt` — Python dependencies required to run the script.
- `.gitignore` — Standard Python, virtual environment, cache, and IDE ignore rules.
- `docs/DESIGN.md` — Visual design & color palette notes (ANSI colors, HTML verdict styling, spacing rules).
- `.github/workflows/syntax-check.yml` — Lightweight GitHub Actions check verifying Python syntax (`py_compile`).

## Quick Start

```bash
pip install -r requirements.txt
python spam_detector.py
```
