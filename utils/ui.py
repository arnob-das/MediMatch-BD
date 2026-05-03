import streamlit as st

def setup_page(title="MediMatch BD"):
    st.set_page_config(
        page_title=title,
        layout="wide",
        initial_sidebar_state="expanded",
    )
    st.markdown("""
    <style>
        .main-title { font-size: 2.2rem; font-weight: 700; color: #1a5276; }
        .sub-title  { font-size: 1rem; color: #555; margin-bottom: 1.5rem; }
        .stat-box   { background: #eaf4fb; border-radius: 8px; padding: 14px 18px;
                      text-align: center; border: 1px solid #aed6f1; }
        .stat-num   { font-size: 1.6rem; font-weight: 700; color: #1a5276; }
        .stat-lbl   { font-size: 0.8rem; color: #666; }
        .saving-badge { background: #d5f5e3; color: #1e8449; font-weight: 600;
                        border-radius: 6px; padding: 3px 10px; font-size: 0.85rem; }
        .expensive-badge { background: #fdecea; color: #922b21; font-weight: 600;
                           border-radius: 6px; padding: 3px 10px; font-size: 0.85rem; }
    </style>
    """, unsafe_allow_html=True)
