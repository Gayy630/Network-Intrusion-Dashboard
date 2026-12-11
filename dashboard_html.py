import streamlit as st

st.set_page_config(layout="wide")
st.title("CIC-IDS2017 Analytics Dashboard")

col1, col2 = st.columns(2)
col1.image("output/1_label_distribution.png")
col2.image("output/3_all_attacks.png")
col1.image("output/2_mean_comparison.png")
col2.image("output/4_data_quality.png") 