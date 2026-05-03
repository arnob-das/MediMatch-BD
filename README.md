---
title: MediMatch BD
emoji: 💊
colorFrom: blue
colorTo: green
sdk: streamlit
sdk_version: "1.35.0"
python_version: "3.11"
app_file: app.py
pinned: false
---




# MediMatch BD — Medicine Alternative Finder

A fast, data-driven web app that helps people in Bangladesh find cheaper alternatives for any medicine and explore generic equivalents. Built entirely with Python, Pandas, and Streamlit.

**GitHub:** [https://github.com/arnob-das/MediMatch-BD](https://github.com/arnob-das/MediMatch-BD)

---

## Features

- **Alternative Finder** — Type any brand name (e.g., Napa, Seclo) and instantly see all medicines with the same generic ingredient, sorted cheapest first with exact savings calculated.
- **Generic Explorer** — Browse all brands, price distributions, and market statistics (min/max/average) for over 1,500 generic ingredients.
- **Smart Search Suggestions** — Fuzzy string matching helps correct misspelled medicine queries automatically.
- No login or registration required. Works seamlessly on both mobile and desktop.

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | Streamlit (Native Multipage Architecture) |
| Backend Engine | Pandas, NumPy |
| Visualizations | Matplotlib |
| Dataset | 19,920+ Bangladesh medicine records |
| Deployment | Docker, Hugging Face Spaces, Render |

## Architecture

```text
medimatch-bd/
├── app.py                     # Main entry point and Home Page
├── pages/
│   ├── 1_Find_Alternatives.py # Search and comparison logic
│   └── 2_Generic_Explorer.py  # Market distribution and exploration
├── utils/
│   └── ui.py                  # Global CSS styles and configurations
├── ml/
│   ├── train.py               # Data pipeline (cleans data and serializes to Pickle)
│   ├── engine.py              # Core data access and search algorithms
│   └── df_clean.pkl           # Pre-processed in-memory database (generated)
├── data/
│   └── medicines.csv          # Raw Kaggle dataset
├── Dockerfile                 # Container configuration
└── requirements.txt           # Python dependencies
```

---

## Run Locally

### Option 1: Docker (Easiest)

```bash
# Build and run the container
docker-compose up --build

# Open http://localhost:8501
```

### Option 2: Python Virtual Environment

```bash
# 1. Clone the repo
git clone https://github.com/arnob-das/MediMatch-BD
cd MediMatch-BD

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Process the data (one-time setup)
python ml/train.py

# 5. Run the app
streamlit run app.py
```

## Core Algorithms & Techniques

Rather than relying on heavy machine learning or slow database queries, this application uses highly optimized Data Engineering techniques:

- **Vectorized Boolean Masking:** Utilizes underlying C-compiled array algorithms within Pandas to filter thousands of rows instantly for exact generic matches.
- **Heuristic Substring Matching:** Powers the search suggestions. Uses two-pass pattern matching (`startswith` followed by `contains`) to gracefully handle user typos.
- **Timsort Sorting Algorithm:** Ranks alternative medicines from cheapest to most expensive using an optimized hybrid sorting algorithm (Merge Sort + Insertion Sort).
- **Data Serialization:** The raw CSV data is pre-processed at build time and serialized into a binary Pickle format (`df_clean.pkl`), eliminating database latency entirely.
