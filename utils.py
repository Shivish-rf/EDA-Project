import streamlit as st 
def summarize_data(df):
    
    st.write(" The Shape Of Your Dataset",df.shape)
    st.write("Total Columns:", df.columns.tolist())
    st.write("Missing values:")
    st.write(df.isnull().sum())
    st.write("Duplicated values:")
    st.write(df.duplicated().sum())
    st.write("Statistical Summary:")
    st.write(df.describe())