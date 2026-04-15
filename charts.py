import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st 
import itertools
import pandas as pd

def plot_graph(df):

    num_val = df.select_dtypes(exclude="object").columns
    cat_type = df.select_dtypes(include="object").columns

    
    st.write("-----Numerical Data Univariate Analysis-----")
    for col in num_val:
        fig, ax = plt.subplots(1,2, figsize=(10,4))

        sns.histplot(df[col], kde=True, ax=ax[0])
        ax[0].set_title(f"Histogram of {col}")

        sns.boxplot(x=df[col], ax=ax[1])
        ax[1].set_title(f"Boxplot of {col}")

        st.pyplot(fig)

    
    st.write("-----Categorical Data Univariate Analysis-----")
    for col in cat_type:
        counts = df[col].value_counts()

        plt.figure(figsize=(6,4))
        sns.barplot(x=counts.index, y=counts.values)
        plt.title(f"{col} Distribution")
        plt.xticks(rotation=45)

        st.pyplot(plt)

    
    for col1, col2 in itertools.combinations(num_val, 2):
        plt.figure(figsize=(6,4))
        sns.scatterplot(x=df[col1], y=df[col2])
        plt.title(f"{col1} vs {col2}")

        st.pyplot(plt)

    
    for num in num_val:
        for col in cat_type:
            plt.figure(figsize=(6,4))
            sns.boxplot(x=df[col], y=df[num])
            plt.title(f"{num} vs {col}")
            plt.xticks(rotation=45)

            st.pyplot(plt)

    
    for col1, col2 in itertools.combinations(cat_type, 2):
        ct = pd.crosstab(df[col1], df[col2])

        plt.figure(figsize=(6,4))
        sns.heatmap(ct, annot=True, fmt='d', cmap='Blues')
        plt.title(f"{col1} vs {col2}")

        st.pyplot(plt)

    
    st.write("-----Multivariate Analysis-----")

    plt.figure(figsize=(6,4))
    sns.heatmap(df[num_val].corr(), annot=True)
    plt.title("Correlation")
    st.pyplot(plt)

    
    st.write("-----Pairplot-----")
    st.pyplot(sns.pairplot(df[num_val]))

    
    for cat in cat_type:
        plt.figure(figsize=(6,4))
        sns.scatterplot(x=df[num_val[0]], y=df[num_val[1]], hue=df[cat])
        plt.title(f"{num_val[0]} vs {num_val[1]} by {cat}")

        st.pyplot(plt)

    
    for cat in cat_type:
        st.write(df.groupby(cat)[num_val[0]].mean())