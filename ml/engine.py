"""
engine.py — Core ML logic called by the Streamlit UI.

Features:
  1. find_alternatives(medicine_name)
       → finds cheaper medicines with the same generic ingredient
  2. get_stats(generic_name)
       → price statistics across all brands for a generic
"""

import os, pickle, re
import numpy as np
import pandas as pd
from scipy.sparse import hstack, csr_matrix

ML_DIR = os.path.dirname(__file__)

def _load():
    with open(os.path.join(ML_DIR, "df_clean.pkl"), "rb") as f:
        df = pickle.load(f)
    return df

DF = _load()


def find_alternatives(medicine_name: str, top_n: int = 10) -> dict:
    """
    Given a brand-name medicine, find all alternatives with the same
    generic ingredient, sorted cheapest first.
    Returns a dict with 'found', 'query', 'generic', 'results', 'savings'.
    """
    medicine_name = medicine_name.strip()

    mask = DF["medicine_name"].str.lower() == medicine_name.lower()
    if not mask.any():
        mask = DF["medicine_name"].str.lower().str.contains(
            re.escape(medicine_name.lower()), na=False
        )

    if not mask.any():
        return {"found": False, "query": medicine_name}

    ref = DF[mask].iloc[0]
    generic = ref["generic_name"]
    ref_price = float(ref["price"])
    ref_category = ref["category_name"]

    same_generic = DF[
        DF["generic_name"].str.lower() == generic.lower()
    ].copy()

    same_generic = same_generic.sort_values("price").head(top_n)

    results = []
    for _, row in same_generic.iterrows():
        saving = ref_price - float(row["price"])
        results.append({
            "medicine_name":    row["medicine_name"],
            "generic_name":     row["generic_name"],
            "category":         row["category_name"],
            "strength":         row["strength"],
            "manufacturer":     row["manufacturer_name"],
            "price":            float(row["price"]),
            "unit":             row["unit"],
            "saving_vs_query":  round(saving, 2),
        })

    cheapest = results[0]["price"] if results else ref_price
    max_saving = round(ref_price - cheapest, 2)

    return {
        "found":        True,
        "query":        medicine_name,
        "generic":      generic,
        "ref_price":    ref_price,
        "ref_category": ref_category,
        "ref_manufacturer": ref["manufacturer_name"],
        "results":      results,
        "max_saving":   max_saving,
        "total_brands": len(same_generic),
    }


def get_generic_stats(generic_name: str) -> dict:
    """
    Return price statistics and brand list for a given generic ingredient.
    """
    mask = DF["generic_name"].str.lower() == generic_name.lower()
    if not mask.any():
        return {"found": False}

    subset = DF[mask].sort_values("price")
    brands = subset[["medicine_name", "manufacturer_name", "category_name",
                      "strength", "price"]].to_dict("records")

    return {
        "found":         True,
        "generic_name":  generic_name,
        "brand_count":   len(subset),
        "price_min":     float(subset["price"].min()),
        "price_max":     float(subset["price"].max()),
        "price_mean":    round(float(subset["price"].mean()), 2),
        "price_median":  round(float(subset["price"].median()), 2),
        "brands":        brands,
    }


def search_medicines(query: str, top_n: int = 10) -> list[str]:
    """Return medicine names matching the query (for search suggestions)."""
    q = query.lower().strip()
    if not q:
        return []
    mask = DF["medicine_name"].str.lower().str.startswith(q)
    results = DF[mask]["medicine_name"].drop_duplicates().head(top_n).tolist()
    if len(results) < top_n:
        mask2 = DF["medicine_name"].str.lower().str.contains(q, na=False)
        extra = DF[mask2]["medicine_name"].drop_duplicates().head(top_n).tolist()
        results = list(dict.fromkeys(results + extra))[:top_n]
    return results


def get_all_generics() -> list[str]:
    return sorted(DF["generic_name"].dropna().unique().tolist())


def get_all_categories() -> list[str]:
    return sorted(DF["category_name"].dropna().unique().tolist())


def get_dataset_stats() -> dict:
    return {
        "total_medicines": len(DF),
        "unique_generics":  DF["generic_name"].nunique(),
        "unique_brands":    DF["medicine_name"].nunique(),
        "manufacturers":    DF["manufacturer_name"].nunique(),
        "categories":       DF["category_name"].nunique(),
        "price_min":        float(DF["price"].min()),
        "price_max":        float(DF["price"].max()),
    }
