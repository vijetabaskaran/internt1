import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.title("Data Cleaning and Visualization App")

uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    df = pd.read_csv("car_data.csv")

st.subheader("Dataset Preview")
st.write(df)

st.subheader("Missing Values")
st.write(df.isnull().sum())

df.fillna(df.mean(numeric_only=True), inplace=True)
df.drop_duplicates(inplace=True)

st.subheader("Cleaned Dataset")
st.write(df)

st.subheader("Statistical Summary")
st.write(df.describe())

st.subheader("Histogram")
numeric_df = df.select_dtypes(include=['number'])
if not numeric_df.empty:
    fig1, ax1 = plt.subplots()
    numeric_df.hist(ax=ax1)
    plt.tight_layout()
    st.pyplot(fig1)

st.subheader("Correlation Heatmap")
if not numeric_df.empty:
    fig2, ax2 = plt.subplots()
    sns.heatmap(numeric_df.corr(), annot=True, ax=ax2)
    st.pyplot(fig2)

cat_cols = df.select_dtypes(include=['object']).columns

st.subheader("Bar Chart")
if len(cat_cols) > 0:
    col = st.selectbox("Select column", cat_cols)
    fig3, ax3 = plt.subplots()
    df[col].value_counts().plot(kind='bar', ax=ax3)
    st.pyplot(fig3)

num_cols = df.select_dtypes(include=['number']).columns

st.subheader("Scatter Plot")
if len(num_cols) > 1:
    x = st.selectbox("X-axis", num_cols)
    y = st.selectbox("Y-axis", num_cols)
    fig4, ax4 = plt.subplots()
    ax4.scatter(df[x], df[y])
    ax4.set_xlabel(x)
    ax4.set_ylabel(y)
    st.pyplot(fig4)

csv = df.to_csv(index=False).encode('utf-8')
st.download_button("Download Cleaned Data", csv, "cleaned_data.csv", "text/csv")