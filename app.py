import streamlit as st

from csv_loader import load_csv

st.title("Streamlit Starter")
uploaded = st.file_uploader("Upload CSV", type=["csv"])
if uploaded is not None:
    df = load_csv(uploaded)
    if df.empty:
        st.warning("The uploaded CSV has no data rows.")
    else:
        st.write(df.head())
        st.bar_chart(df.select_dtypes("number"))
