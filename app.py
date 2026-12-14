import streamlit as st
import pandas as pd

st.title("FedEx Supplychain Dashboard")
st.write("Welcome to my Supply Chain Analytics Project")
df = pd.read_csv("SCMS_Delivery_History_Dataset.csv")
df["Freight Cost Numeric"] = pd.to_numeric(
    df["Freight Cost (USD)"],
    errors="coerce"
)

df["Scheduled Date"] = pd.to_datetime(
    df["Scheduled Delivery Date"],
    format="%d-%b-%y",
    errors="coerce"
)

df["Delivered Date"] = pd.to_datetime(
    df["Delivered to Client Date"],
    format="%d-%b-%y",
    errors="coerce"
)

df["Delivery Delay"] = (
    df["Delivered Date"] - df["Scheduled Date"]
).dt.days

df["Delivery Status"] = "On-time"

df.loc[df["Delivery Delay"] > 0, "Delivery Status"] = "Late"
df.loc[df["Delivery Delay"] < 0, "Delivery Status"] = "Early"

df.loc[df["Delivery Delay"].isna(), "Delivery Status"] = "Unknown"

st.sidebar.header("Dashboard Filters")

country = st.sidebar.selectbox(
    "Select Country",
    ["All"] + sorted(df["Country"].dropna().unique().tolist())
)

shipment = st.sidebar.selectbox(
    "Select Shipment Mode",
    ["All"] + sorted(df["Shipment Mode"].dropna().unique().tolist())
)

product = st.sidebar.selectbox(
    "Select Product Group",
    ["All"] + sorted(df["Product Group"].dropna().unique().tolist())
)
filtered_df = df.copy()

if country != "All":
    filtered_df = filtered_df[filtered_df["Country"] == country]

if shipment != "All":
    filtered_df = filtered_df[filtered_df["Shipment Mode"] == shipment]

if product != "All":
    filtered_df = filtered_df[filtered_df["Product Group"] == product]

st.write("Dataset Preview")
st.dataframe(filtered_df.head())
st.subheader("Key Performance Indicators")

col1, col2, col3 = st.columns(3)

col1.metric("Total Shipments", len(filtered_df))
col2.metric("Total Countries", filtered_df["Country"].nunique())
col3.metric("Total Vendors", filtered_df["Vendor"].nunique())

st.subheader("Financial Performance")

total_value = filtered_df["Line Item Value"].sum()

st.metric("Total Line Item Value", f"${total_value:,.2f}")

total_freight = filtered_df["Freight Cost Numeric"].sum()

st.metric("Total Freight Cost", f"${total_freight:,.2f}")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Product Group Distribution")
    product_counts = filtered_df["Product Group"].value_counts()
    st.bar_chart(product_counts)

with col2:
    st.subheader("Shipment Mode Distribution")
    shipment_counts = filtered_df["Shipment Mode"].value_counts()
    st.bar_chart(shipment_counts)
col1, col2 = st.columns(2)

with col1:
    st.subheader("Top 10 Countries by Shipments")
    country_counts = filtered_df["Country"].value_counts().head(10)
    st.bar_chart(country_counts)

with col2:
    st.subheader("Total Transaction Value by Product Group")
    value_by_group = filtered_df.groupby("Product Group")["Line Item Value"].sum()
    st.bar_chart(value_by_group)

col1, col2 = st.columns(2)

with col1:
    st.subheader("Total Freight Cost by Shipment Mode")
    freight_by_mode = filtered_df.groupby("Shipment Mode")["Freight Cost Numeric"].sum()
    st.bar_chart(freight_by_mode)

with col2:
    st.subheader("Top 10 Vendors by Shipments")
    vendor_counts = filtered_df["Vendor"].value_counts().head(10)
    st.bar_chart(vendor_counts)

col1, col2 = st.columns(2)

with col1:
    st.subheader("Top 10 Manufacturing Sites")
    site_counts = filtered_df["Manufacturing Site"].value_counts().head(10)
    st.bar_chart(site_counts)

with col2:
    st.subheader("Top 10 Dosage Forms")
    dosage_counts = filtered_df["Dosage Form"].value_counts().head(10)
    st.bar_chart(dosage_counts)

st.subheader("Top 10 Countries by Transaction Value")

country_value = filtered_df.groupby("Country")["Line Item Value"].sum().sort_values(ascending=False).head(10)

st.bar_chart(country_value)

col1, col2 = st.columns(2)

with col1:
    st.subheader("Shipment Distribution by Sub Classification")
    classification_counts = filtered_df["Sub Classification"].value_counts()
    st.bar_chart(classification_counts)

with col2:
    st.subheader("Vendor INCOTERM Distribution")
    inco_counts = filtered_df["Vendor INCO Term"].value_counts()
    st.bar_chart(inco_counts)

col1, col2 = st.columns(2)

with col1:
    st.subheader("Shipments by Managed By")
    managed_counts = filtered_df["Managed By"].value_counts()
    st.bar_chart(managed_counts)

with col2:
    st.subheader("Delivery Performance by Status")
    delivery_counts = filtered_df["Delivery Status"].value_counts()
    st.bar_chart(delivery_counts)