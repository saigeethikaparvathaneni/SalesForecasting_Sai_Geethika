import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Sales Forecast Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Sales Forecast Dashboard")

# -----------------------------
# Load Data
# -----------------------------
df = pd.read_csv("Superstore.csv")

forecast_df = pd.read_csv("forecast_results.csv")

anomalies_df = pd.read_csv("anomalies.csv")

cluster_df = pd.read_csv("cluster_results.csv")

# Convert Dates
df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    dayfirst=True
)

forecast_df["ds"] = pd.to_datetime(forecast_df["ds"])

anomalies_df["Order Date"] = pd.to_datetime(
    anomalies_df["Order Date"]
)

# -----------------------------
# Sidebar
# -----------------------------
page = st.sidebar.radio(
    "Navigation",
    [
        "Sales Overview",
        "Forecast Explorer",
        "Anomaly Report",
        "Product Demand Segments"
    ]
)

# ==========================================================
# PAGE 1
# ==========================================================

if page == "Sales Overview":

    st.header("Sales Overview Dashboard")

    yearly = df.groupby(
        df["Order Date"].dt.year
    )["Sales"].sum()

    fig, ax = plt.subplots(figsize=(8,5))

    yearly.plot(
        kind="bar",
        ax=ax
    )

    ax.set_title("Total Sales by Year")

    st.pyplot(fig)

    monthly = df.groupby(
        pd.Grouper(
            key="Order Date",
            freq="ME"
        )
    )["Sales"].sum()

    fig, ax = plt.subplots(figsize=(10,5))

    monthly.plot(ax=ax)

    ax.set_title("Monthly Sales Trend")

    st.pyplot(fig)

    st.subheader("Interactive Filters")

    region = st.selectbox(
        "Region",
        sorted(df["Region"].unique())
    )

    category = st.selectbox(
        "Category",
        sorted(df["Category"].unique())
    )

    filtered = df[
        (df["Region"] == region) &
        (df["Category"] == category)
    ]

    st.dataframe(filtered)

# ==========================================================
# PAGE 2
# ==========================================================

elif page == "Forecast Explorer":

    st.header("Forecast Explorer")

    option = st.selectbox(
        "Select Category",
        sorted(df["Category"].unique())
    )

    horizon = st.slider(
        "Forecast Horizon (Months)",
        1,
        3,
        3
    )

    st.write("Forecast")

    fig, ax = plt.subplots(figsize=(10,5))

    ax.plot(
        forecast_df["ds"].tail(horizon),
        forecast_df["yhat"].tail(horizon),
        marker="o"
    )

    ax.set_title("Sales Forecast")

    plt.xticks(rotation=45)

    st.pyplot(fig)

    st.subheader("Forecast Values")

    st.dataframe(
        forecast_df[["ds","yhat"]].tail(horizon)
    )

    st.metric("MAE", "8317.420616666665")

    st.metric("RMSE", "10824.749455445915")

# ==========================================================
# PAGE 3
# ==========================================================

elif page == "Anomaly Report":

    st.header("Anomaly Report")

    fig, ax = plt.subplots(figsize=(12,5))

    ax.plot(
        anomalies_df["Order Date"],
        anomalies_df["Sales"],
        marker="o"
    )

    ax.set_title("Detected Anomalies")

    plt.xticks(rotation=45)

    st.pyplot(fig)

    st.subheader("Anomaly Table")

    st.dataframe(anomalies_df)

# ==========================================================
# PAGE 4
# ==========================================================

elif page == "Product Demand Segments":

    st.header("Product Demand Segments")

    fig, ax = plt.subplots(figsize=(8,5))

    ax.scatter(
        cluster_df["Total_Sales"],
        cluster_df["Sales_Volatility"],
        c=cluster_df["Cluster"]
    )

    ax.set_xlabel("Total Sales")

    ax.set_ylabel("Sales Volatility")

    ax.set_title("Demand Clusters")

    st.pyplot(fig)

    st.subheader("Cluster Table")

    st.dataframe(
        cluster_df[
            [
                "Sub-Category",
                "Cluster_Name"
            ]
        ]
    )