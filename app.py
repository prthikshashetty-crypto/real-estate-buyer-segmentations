
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Real Estate Buyer Intelligence",
    page_icon="🏠",
    layout="wide"
)

st.title("🏠 Real Estate Buyer Segmentation")
st.subheader("Buyer Intelligence and Investment Profiling Dashboard")

uploaded_file = st.file_uploader(
    "Upload your real_estate_buyers.csv file",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
elif __import__("os").path.exists("real_estate_buyers.csv"):
    df = pd.read_csv("real_estate_buyers.csv")
else:
    st.info("Please upload your project CSV file to view the dashboard.")
    st.stop()

st.sidebar.header("Dashboard Filters")

countries = st.sidebar.multiselect(
    "Select Country",
    df["country"].unique(),
    default=list(df["country"].unique())
)

purposes = st.sidebar.multiselect(
    "Acquisition Purpose",
    df["acquisition_purpose"].unique(),
    default=list(df["acquisition_purpose"].unique())
)

filtered_df = df[
    (df["country"].isin(countries)) &
    (df["acquisition_purpose"].isin(purposes))
]

st.header("Buyer Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Buyers", len(filtered_df))
col2.metric("Investment Buyers",
            (filtered_df["acquisition_purpose"] == "Investment").sum())
col3.metric("Corporate Clients",
            (filtered_df["client_type"] == "Corporate").sum())

st.divider()

st.header("Buyer Segmentation")

if "KMeans_Cluster" in filtered_df.columns:
    fig1 = px.histogram(
        filtered_df,
        x="KMeans_Cluster",
        title="Buyer Distribution by K-Means Cluster",
        color="KMeans_Cluster"
    )
    st.plotly_chart(fig1, use_container_width=True)

st.header("Geographic Analysis")

fig2 = px.bar(
    filtered_df["country"].value_counts().reset_index(),
    x="country",
    y="count",
    title="Buyers by Country",
    labels={"country": "Country", "count": "Buyers"}
)
st.plotly_chart(fig2, use_container_width=True)

st.header("Investment Purpose")

fig3 = px.pie(
    filtered_df,
    names="acquisition_purpose",
    title="Investment vs Personal Use"
)
st.plotly_chart(fig3, use_container_width=True)

st.header("Buyer Satisfaction")

fig4 = px.box(
    filtered_df,
    x="KMeans_Cluster",
    y="satisfaction_score",
    title="Satisfaction by Buyer Cluster",
    color="KMeans_Cluster"
)
st.plotly_chart(fig4, use_container_width=True)

st.header("Buyer Data")
st.dataframe(filtered_df, use_container_width=True)

st.success("Buyer analysis dashboard loaded successfully!")
