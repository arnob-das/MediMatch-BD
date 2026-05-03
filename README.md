# MediMatch BD — Medicine Alternative Finder

A smart AI-powered web app that helps people in Bangladesh find cheaper alternatives for any medicine, explore generics, and predict medicine prices — built with Python, Scikit-learn, and Streamlit.

**Live Demo:** *(your deployment link here)*
**GitHub:** *(your repo link here)*

---

## Features

- **🔍 Alternative Finder** — type any brand name (e.g. Napa, Seclo) and instantly see all medicines with the same generic ingredient, sorted cheapest first with savings highlighted
- **Price Predictor** — ML model (TF-IDF + Ridge Regression) trained on 19,000+ medicines predicts price from generic name, category, and strength
- **Generic Explorer** — browse all brands, price distributions, and statistics for any of 1,597 generic ingredients
- No login or registration required
- Works on mobile and desktop

## Tech Stack

| Layer | Technology |
|---|---|
| UI | Streamlit |
| ML Model | Scikit-learn (TF-IDF + Ridge Regression) |
| Data | Pandas, NumPy |
| Visualizations | Matplotlib |
| Dataset | 19,920 Bangladesh medicines |
| Deployment | Docker + Render (free) |

## Architecture

```
medimatch/
├── app.py               # Streamlit UI (3 pages)
├── ml/
│   ├── train.py         # Data cleaning + model training (run once)
│   ├── engine.py        # Core ML logic (alternatives, prediction, stats)
│   ├── df_clean.pkl     # Cleaned dataset (generated)
│   ├── price_model.pkl  # Trained Ridge model (generated)
│   └── tfidf.pkl        # TF-IDF vectorizer (generated)
├── data/
│   └── medicines.csv    # Raw dataset
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

---

## Run Locally

### Option 1: Python (fastest)

```bash
# 1. Clone the repo
git clone https://github.com/your-username/medimatch-bd
cd medimatch-bd

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Train the model (one-time, takes ~30 seconds)
python ml/train.py

# 5. Run the app
streamlit run app.py
```

Open http://localhost:8501 in your browser.

### Option 2: Docker

```bash
# Build and run (model trains automatically during build)
docker-compose up --build

# Open http://localhost:8501
```

---

## Deploy for Free on Render

Render is the easiest free hosting for Streamlit + Docker apps.

### Step 1 — Push to GitHub

```bash
git init
git add .
git commit -m "Initial commit — MediMatch BD"
git remote add origin https://github.com/YOUR_USERNAME/medimatch-bd.git
git push -u origin main
```

### Step 2 — Create a Render account

Go to https://render.com and sign up with your GitHub account.

### Step 3 — New Web Service

1. Click **New → Web Service**
2. Connect your GitHub repo
3. Fill in the settings:

| Setting | Value |
|---|---|
| **Name** | medimatch-bd |
| **Environment** | Docker |
| **Branch** | main |
| **Plan** | Free |

4. Click **Create Web Service**

Render will automatically build your Docker image and deploy. The first build takes 3–5 minutes because it installs packages and trains the model.

### Step 4 — Your live URL

Render gives you a URL like: `https://medimatch-bd.onrender.com`

> **Note:** On the free plan, the app sleeps after 15 minutes of inactivity and takes ~30 seconds to wake up on the next visit. This is normal for free tier.

---

## Alternative Free Hosting — Hugging Face Spaces

If you want zero sleep time, use Hugging Face Spaces (also free).

### Step 1 — Create a Space

1. Go to https://huggingface.co/spaces
2. Click **Create new Space**
3. Choose **Streamlit** as the SDK
4. Set visibility to **Public**

### Step 2 — Add files

Upload these files to your Space (via the web UI or git):
- `app.py`
- `requirements.txt`
- `ml/train.py`
- `ml/engine.py`
- `data/medicines.csv`

### Step 3 — Add a setup script

Create a file called `setup.sh` in the root:

```bash
#!/bin/bash
python ml/train.py
```

HF Spaces will run this before starting the Streamlit app.

> Hugging Face Spaces stays always-on for public spaces and never sleeps.

---

## ML Model Details

### Alternative Finder
- **Method:** Exact string match on `generic_name` column
- **Logic:** Find the reference medicine → extract its generic → query all medicines sharing that generic → sort by price ascending
- **No ML needed here** — it's a smart database lookup, which is exactly how real pharmacy systems work

### Price Predictor
- **Features:** TF-IDF on `(generic_name + category_name)` (3000 features, unigrams + bigrams) + numeric strength value
- **Target:** `log(price)` — log-transformed to handle the highly skewed price distribution (range: ৳0.09 to ৳48,000)
- **Model:** Ridge Regression (alpha=10) — fast, interpretable, no overfitting
- **Why not deep learning?** Ridge works better here because the features are sparse TF-IDF vectors. Deep learning needs dense embeddings and much more data to beat Ridge on tabular text tasks.

---

## For Your Resume

**Project title:** MediMatch BD — AI-Powered Medicine Alternative Finder

**Bullet points:**
- Built a Streamlit web application serving 19,920 Bangladesh medicine records, enabling users to find cheaper generic-equivalent alternatives with real-time price comparison charts
- Trained a Ridge Regression model (Scikit-learn) on TF-IDF features extracted from generic names and medicine categories to predict per-unit medicine prices with market range validation
- Designed a 3-page no-auth UI with alternative finder, ML price predictor, and generic explorer; deployed via Docker on Render (free tier) with zero infrastructure cost
- Engineered a data cleaning pipeline handling 19,957 raw records: outlier removal, numeric strength extraction via regex, and text normalization for 1,597 unique generics across 212 categories
