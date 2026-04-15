import streamlit as st 
import pandas as pd 
from utils import summarize_data
from charts import  plot_graph
st.set_page_config(page_title="EDA Dashboard",layout="wide")
st.title("CSV Analyzer")
uploaded_file = st.file_uploader("upload Your CSV file",type=['csv'])
if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.subheader("Data Preview")
    st.dataframe(df.head())
    st.subheader("Basic Info")
    summarize_data(df)
    st.subheader("Visualization")
    if st.button("Show Graphs"):
        plot_graph(df)
    