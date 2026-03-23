import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from model import load_data, preprocess_data, train_kmeans
from utils import assign_segment_labels, marketing_recommendation

st.title("Customer Segmentation and marketing recommendation system")

upload_file = st.file_uploader("Upload your customer data (CSV)", type=["csv"])


if upload_file:
    df = pd.read_csv(upload_file)
    
    st.subheader("Customer Data")
    st.write(df.head())


    scaled_data, scaler = preprocess_data(df)


    kmeans, kmean  = train_kmeans(scaled_data, k = 5)
    df["cluster"] = kmean 


    df = assign_segment_labels(df)

    st.subheader("Segmented Customer Data")
    st.write(df.head())


    fig, ax = plt.subplots()
    scatter = ax.scatter(df["Annual Income (k$)"], df["Spending Score (1-100)"], c=df["cluster"])

    ax.set_xlabel("Income")
    ax.set_ylabel("Spending score")
    st.pyplot(fig)


    st.subheader("Marketing Recommedation")
    
    
    for segment in df["segment"].unique():
        st.write(f"### {segment}")
        st.write(marketing_recommendation(segment))


    