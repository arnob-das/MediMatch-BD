import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use("Agg")
import sys, os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from ml.engine import find_alternatives, search_medicines
from utils.ui import setup_page

setup_page("Find Alternatives | MediMatch BD")

st.markdown('<div class="main-title">Find Cheaper Alternatives</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Type a medicine brand name to find all equivalent medicines with the same generic ingredient, sorted by price.</div>', unsafe_allow_html=True)

col1, col2 = st.columns([3, 1])
with col1:
    medicine_input = st.text_input(
        "Medicine name",
        placeholder="e.g. Napa, Seclo, Amdocal, Fimoxyl...",
        label_visibility="collapsed",
    )
with col2:
    top_n = st.selectbox("Show top", [10, 20, 30, 50], label_visibility="collapsed")

if medicine_input and len(medicine_input) >= 2:
    suggestions = search_medicines(medicine_input, top_n=8)
    if suggestions and suggestions[0].lower() != medicine_input.lower():
        st.caption("Did you mean: " + " · ".join(f"**{s}**" for s in suggestions[:5]))

if st.button("Search", type="primary", use_container_width=False) or medicine_input:
    if medicine_input.strip():
        with st.spinner("Searching..."):
            result = find_alternatives(medicine_input.strip(), top_n=top_n)

        if not result["found"]:
            st.error(f"No medicine found matching **'{medicine_input}'**. Try a different spelling.")
        else:
            st.markdown("---")
            c1, c2, c3, c4 = st.columns(4)
            c1.metric("Searched Medicine", result["query"])
            c2.metric("Generic Ingredient", result["generic"])
            c3.metric("Reference Price", f"৳ {result['ref_price']:.2f}")
            c4.metric("Max Saving", f"৳ {result['max_saving']:.2f}" if result['max_saving'] > 0 else "—",
                      delta=f"-{result['max_saving']:.2f}" if result['max_saving'] > 0 else None,
                      delta_color="inverse")

            st.markdown(f"**{result['total_brands']} brand(s)** found with generic: `{result['generic']}`")
            st.markdown("---")

            df_res = pd.DataFrame(result["results"])

            def highlight_rows(row):
                if row["medicine_name"].lower() == result["query"].lower():
                    return ["background-color: #fef9e7"] * len(row)
                elif row["price"] == df_res["price"].min():
                    return ["background-color: #eafaf1"] * len(row)
                return [""] * len(row)

            df_display = df_res[["medicine_name", "generic_name", "category",
                                 "strength", "manufacturer", "price", "saving_vs_query"]].copy()
            df_display.columns = ["Brand", "Generic", "Category", "Strength",
                                   "Manufacturer", "Price (৳)", "Saving (৳)"]
            df_display["Price (৳)"] = df_display["Price (৳)"].map(lambda x: f"{x:.2f}")
            df_display["Saving (৳)"] = df_display["Saving (৳)"].map(
                lambda x: f"+ {x:.2f}" if x > 0 else ("—" if x == 0 else f"- {abs(x):.2f}")
            )

            st.dataframe(
                df_display,
                use_container_width=True,
                hide_index=True,
            )

            if len(result["results"]) > 1:
                st.markdown("#### Price Comparison Chart")
                fig, ax = plt.subplots(figsize=(10, max(3, len(result["results"]) * 0.4)))
                brands = [r["medicine_name"] for r in result["results"]]
                prices = [r["price"] for r in result["results"]]
                colors = ["#2ecc71" if p == min(prices) else
                          "#e74c3c" if r["medicine_name"].lower() == result["query"].lower() else
                          "#3498db"
                          for p, r in zip(prices, result["results"])]
                bars = ax.barh(brands, prices, color=colors)
                ax.set_xlabel("Price (Tk)")
                ax.set_title(f"Price comparison — Generic: {result['generic']}")
                for bar, price in zip(bars, prices):
                    ax.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height()/2,
                            f"Tk {price:.1f}", va="center", fontsize=8)
                ax.invert_yaxis()
                plt.tight_layout()
                st.pyplot(fig)
                plt.close()

                st.caption("Green: Cheapest · Red: Your searched medicine · Blue: Other alternatives")
