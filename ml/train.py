"""
train.py — Run once to preprocess data and save ML artifacts.
Produces:
  ml/df_clean.pkl       — cleaned DataFrame
  ml/price_model.pkl    — price prediction pipeline (TF-IDF + Ridge)
  ml/label_encoder.pkl  — category label encoder
"""

import pandas as pd
import numpy as np
import pickle, re, os
import warnings
warnings.filterwarnings("ignore")

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "medicines.csv")
OUT_DIR   = os.path.dirname(__file__)


def extract_numeric_strength(s: str) -> float:
    """Pull the first number out of a strength string like '500 mg'."""
    if not s or not isinstance(s, str):
        return 0.0
    m = re.search(r"(\d+\.?\d*)", s)
    if not m:
        return 0.0
    try:
        return float(m.group(1))
    except ValueError:
        return 0.0


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df = df.dropna(subset=["price"])
    df = df[df["price"] > 0]
    df = df[df["price"] < 50_000]            # remove extreme outliers

    df["generic_name"]  = df["generic_name"].fillna("").str.strip()
    df["strength"]      = df["strength"].fillna("").str.strip()
    df["category_name"] = df["category_name"].fillna("Unknown").str.strip()
    df["manufacturer_name"] = df["manufacturer_name"].fillna("Unknown").str.strip()
    df["medicine_name"] = df["medicine_name"].fillna("").str.strip()

    df["strength_num"]  = df["strength"].apply(extract_numeric_strength)

    # combined text feature for similarity search
    df["search_text"]   = (
        df["generic_name"] + " " +
        df["category_name"] + " " +
        df["strength"]
    ).str.lower()

    return df.reset_index(drop=True)





def main():
    print("Loading data...")
    df_raw = pd.read_csv(DATA_PATH)
    print(f"  Raw rows: {len(df_raw)}")

    print("Cleaning...")
    df = clean_data(df_raw)
    print(f"  Clean rows: {len(df)}")

    print("Saving artifacts...")
    with open(os.path.join(OUT_DIR, "df_clean.pkl"), "wb") as f:
        pickle.dump(df, f)

    print("Done! Artifacts saved to ml/")
    print(f"  Unique generics: {df['generic_name'].nunique()}")
    print(f"  Unique categories: {df['category_name'].nunique()}")
    print(f"  Price range: {df['price'].min():.1f} — {df['price'].max():.1f} BDT")


if __name__ == "__main__":
    main()
