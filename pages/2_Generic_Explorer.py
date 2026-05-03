import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use("Agg")
import sys, os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from ml.engine import get_generic_stats, get_all_generics
from utils.ui import setup_page

setup_page("Generic Explorer | MediMatch BD")

st.markdown('<div class="main-title">Generic Ingredient Explorer</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Explore all brands, price distribution, and statistics for any generic ingredient.</div>', unsafe_allow_html=True)

all_generics = get_all_generics()
selected = st.selectbox("Select generic ingredient", all_generics)

if selected:
    with st.spinner("Loading..."):
        stats = get_generic_stats(selected)

    if not stats["found"]:
        st.error("Generic not found.")
    else:
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Brands Available", stats["brand_count"])
        c2.metric("Cheapest", f"৳ {stats['price_min']:.2f}")
        c3.metric("Average", f"৳ {stats['price_mean']:.2f}")
        c4.metric("Most Expensive", f"৳ {stats['price_max']:.2f}")

        st.markdown("---")
        col_chart, col_table = st.columns([1, 1])

        with col_chart:
            st.markdown("#### Price Distribution")
            prices = [b["price"] for b in stats["brands"]]
            fig, ax = plt.subplots(figsize=(5, 3))
            ax.hist(prices, bins=min(20, len(prices)), color="#3498db",
                    edgecolor="white", alpha=0.8)
            ax.axvline(stats["price_mean"], color="#e74c3c", linestyle="--",
                       label=f"Mean Tk {stats['price_mean']:.1f}")
            ax.axvline(stats["price_median"], color="#2ecc71", linestyle="--",
                       label=f"Median Tk {stats['price_median']:.1f}")
            ax.set_xlabel("Price (Tk)")
            ax.set_ylabel("Count")
            ax.legend(fontsize=8)
            plt.tight_layout()
            st.pyplot(fig)
            plt.close()

        with col_table:
            st.markdown("#### All Brands")
            df_brands = pd.DataFrame(stats["brands"])
            df_brands = df_brands[["medicine_name", "manufacturer_name",
                                    "category_name", "strength", "price"]]
            df_brands.columns = ["Brand", "Manufacturer", "Category", "Strength", "Price (৳)"]
            df_brands["Price (৳)"] = df_brands["Price (৳)"].map(lambda x: f"{x:.2f}")
            st.dataframe(df_brands, use_container_width=True, hide_index=True, height=280)
