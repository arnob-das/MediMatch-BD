import streamlit as st
import sys, os

sys.path.insert(0, os.path.dirname(__file__))

from ml.engine import get_dataset_stats
from utils.ui import setup_page

setup_page("Home | MediMatch BD")

st.markdown('<div class="main-title">MediMatch BD</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Find cheaper alternatives for any medicine in Bangladesh.</div>', unsafe_allow_html=True)

st.write("Welcome to MediMatch BD! Use the sidebar to navigate through the app.")

st.divider()

stats = get_dataset_stats()
st.markdown("### Dataset Overview")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Medicines", f"{stats['total_medicines']:,}")
col2.metric("Unique Generics", f"{stats['unique_generics']:,}")
col3.metric("Manufacturers", f"{stats['manufacturers']:,}")
col4.metric("Categories", f"{stats['categories']:,}")

st.divider()
st.markdown("Data source: [All medicine and drug price data(20k) Bangladesh](https://www.kaggle.com/datasets/toriqulstu/all-medicine-and-drug-price-data20k-bangladesh)")
