import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

st.set_page_config(
    page_title="Pricing Analysis Dashboard",
    page_icon="📅",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>

/* Main Background */
.main{
    background-color:#0E1117;
}

/* Main Title */
h1{
    color:#00E5FF;
    text-align:center;
    font-weight:bold;
}

/* Section Headings */
h2,h3{
    color:#FFD700;
    font-weight:bold;
}

/* Sidebar */
section[data-testid="stSidebar"]{
    background-color:#1C1C1C;
}

/* KPI Cards */
div[data-testid="metric-container"]{
    background:#1e293b;
    border:1px solid #3b82f6;
    padding:20px;
    border-radius:15px;
    box-shadow:0px 4px 10px rgba(0,0,0,0.3);
}

/* KPI Labels */
div[data-testid="metric-container"] label{
    color:white !important;
    font-size:15px;
}

/* KPI Values */
div[data-testid="metric-container"] div{
    color:#00E5FF !important;
    font-weight:bold;
    font-size:22px;
}

/* Buttons */
.stButton>button,
.stDownloadButton>button{
    width:100%;
    background:#2563EB;
    color:white;
    border:none;
    border-radius:10px;
    font-weight:bold;
}

.stButton>button:hover,
.stDownloadButton>button:hover{
    background:#1D4ED8;
    color:white;
}

/* DataFrame */
[data-testid="stDataFrame"]{
    border-radius:10px;
}

/* Horizontal Line */
hr{
    border:1px solid #3b82f6;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<div style="
background:linear-gradient(90deg,#0F766E,#14B8A6);
padding:20px;
border-radius:15px;
text-align:center;
margin-bottom:20px;
">

<h1 style="color:white;">
📅 Pricing Analysis
</h1>

<p style="color:white;font-size:18px;">
May 2022 Sales Performance & Business Insights using Python,Streamlit & Plotly
</p>

</div>
""", unsafe_allow_html=True)

df = pd.read_csv("data/Pricing_Analysis_Cleaned.csv")

st.sidebar.header("📌 Filters")

category = st.sidebar.selectbox(
    "Select Category",
    ["All"] + sorted(df["Category"].dropna().unique())
)

catalog = st.sidebar.selectbox(
    "Select Catalog",
    ["All"] + sorted(df["Catalog"].dropna().unique())
)

st.sidebar.markdown("---")

st.sidebar.info("""
**📅 Pricing Analysis Dashboard**

👩‍💻 Developed by **Pooja**

📊 Built with Streamlit + Plotly + Python
""")

filtered_df = df.copy()

if category != "All":
    filtered_df = filtered_df[filtered_df["Category"] == category]

if catalog != "All":
    filtered_df = filtered_df[filtered_df["Catalog"] == catalog]

# Convert price columns to numeric

mrp_columns = [
    "TP",
    "MRP Old",
    "Final MRP Old",
    "Ajio MRP",
    "Amazon MRP",
    "Amazon FBA MRP",
    "Flipkart MRP",
    "Limeroad MRP",
    "Myntra MRP",
    "Paytm MRP",
    "Snapdeal MRP",
    "Weight"
]

for col in mrp_columns:
    filtered_df[col] = (
        filtered_df[col]
        .astype(str)
        .str.replace("₹", "", regex=False)
        .str.replace(",", "", regex=False)
        .str.strip()
    )

    filtered_df[col] = pd.to_numeric(filtered_df[col], errors="coerce")

st.markdown("---")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("📦 Total SKU", filtered_df["Sku"].nunique())

with c2:
    st.metric("📂 Categories", filtered_df["Category"].nunique())

with c3:
    st.metric("📚 Catalogs", filtered_df["Catalog"].nunique())

with c4:
    st.metric("⚖ Avg Weight", f"{filtered_df['Weight'].mean():.2f}")

st.markdown("---")
st.subheader("🛒 Marketplace Average MRP Comparison")

marketplace_avg = pd.DataFrame({
    "Marketplace": [
        "Amazon",
        "Amazon FBA",
        "Flipkart",
        "Myntra",
        "Ajio",
        "Limeroad",
        "Paytm",
        "Snapdeal"
    ],
    "Average MRP": [
        filtered_df["Amazon MRP"].mean(),
        filtered_df["Amazon FBA MRP"].mean(),
        filtered_df["Flipkart MRP"].mean(),
        filtered_df["Myntra MRP"].mean(),
        filtered_df["Ajio MRP"].mean(),
        filtered_df["Limeroad MRP"].mean(),
        filtered_df["Paytm MRP"].mean(),
        filtered_df["Snapdeal MRP"].mean()
    ]
})

fig = px.bar(
    marketplace_avg,
    x="Marketplace",
    y="Average MRP",
    text="Average MRP",
    color="Average MRP",
    color_continuous_scale="Turbo",
    title="Average MRP Across Marketplaces"
)

fig.update_traces(
    texttemplate="₹ %{text:.0f}",
    textposition="outside"
)

fig.update_layout(
    height=550,
    title_x=0.25,
    xaxis_title="Marketplace",
    yaxis_title="Average MRP (₹)"
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("📂 Category-wise Average MRP")

category_mrp = (
    filtered_df.groupby("Category", as_index=False)["Amazon MRP"]
    .mean()
    .sort_values(by="Amazon MRP", ascending=False)
)

fig = px.bar(
    category_mrp,
    x="Category",
    y="Amazon MRP",
    text="Amazon MRP",
    color="Amazon MRP",
    color_continuous_scale="Viridis",
    title="Average Amazon MRP by Category"
)

fig.update_traces(
    texttemplate="₹ %{text:.0f}",
    textposition="outside"
)

fig.update_layout(
    height=500,
    title_x=0.25,
    xaxis_title="Category",
    yaxis_title="Average MRP (₹)"
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("💎 Top 10 Expensive Products")

top_products = (
    filtered_df.sort_values(by="Amazon MRP", ascending=False)
    .head(10)
)

fig = px.bar(
    top_products,
    x="Amazon MRP",
    y="Sku",
    orientation="h",
    text="Amazon MRP",
    color="Amazon MRP",
    color_continuous_scale="Plasma",
    title="Top 10 Products by Amazon MRP"
)

fig.update_traces(
    texttemplate="₹ %{text:.0f}",
    textposition="outside"
)

fig.update_layout(
    height=550,
    title_x=0.25,
    yaxis=dict(categoryorder="total ascending")
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("📍 Weight vs Amazon MRP")

# Scatter plot ke liye sirf valid rows use karo
scatter_df = filtered_df.dropna(subset=["Weight", "Amazon MRP"])

fig = px.scatter(
    scatter_df,
    x="Weight",
    y="Amazon MRP",
    color="Category",
    size="Amazon MRP",
    hover_data=["Sku", "Catalog"],
    title="Weight vs Amazon MRP"
)

fig.update_layout(
    height=550,
    title_x=0.25,
    xaxis_title="Weight",
    yaxis_title="Amazon MRP (₹)"
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("💎 Top 10 Expensive Products")

top_products = (
    filtered_df.sort_values("Amazon MRP", ascending=False)
    .head(10)
)

fig = px.bar(
    top_products,
    x="Amazon MRP",
    y="Sku",
    orientation="h",
    color="Amazon MRP",
    text="Amazon MRP",
    color_continuous_scale="Plasma",
    title="Top 10 Products by Amazon MRP"
)

fig.update_traces(
    texttemplate="₹ %{text:,.0f}",
    textposition="outside"
)

fig.update_layout(
    height=550,
    title_x=0.25,
    yaxis=dict(categoryorder="total ascending")
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("📦 Amazon MRP Distribution")

box_df = filtered_df.dropna(subset=["Amazon MRP"])

fig = px.box(
    box_df,
    y="Amazon MRP",
    color="Category",
    title="Amazon MRP Distribution by Category"
)

fig.update_layout(
    height=550,
    title_x=0.25,
    yaxis_title="Amazon MRP (₹)"
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("📈 Amazon MRP Histogram")

hist_df = filtered_df.dropna(subset=["Amazon MRP"])

fig = px.histogram(
    hist_df,
    x="Amazon MRP",
    nbins=20,
    color="Category",
    title="Distribution of Amazon MRP"
)

fig.update_layout(
    height=550,
    title_x=0.25,
    xaxis_title="Amazon MRP (₹)",
    yaxis_title="Number of Products"
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("🥧 Marketplace Average MRP Share")

pie_data = pd.DataFrame({
    "Marketplace": [
        "Amazon",
        "Amazon FBA",
        "Flipkart",
        "Myntra",
        "Ajio",
        "Limeroad",
        "Paytm",
        "Snapdeal"
    ],
    "Average MRP": [
        filtered_df["Amazon MRP"].mean(),
        filtered_df["Amazon FBA MRP"].mean(),
        filtered_df["Flipkart MRP"].mean(),
        filtered_df["Myntra MRP"].mean(),
        filtered_df["Ajio MRP"].mean(),
        filtered_df["Limeroad MRP"].mean(),
        filtered_df["Paytm MRP"].mean(),
        filtered_df["Snapdeal MRP"].mean()
    ]
})

fig = px.pie(
    pie_data,
    names="Marketplace",
    values="Average MRP",
    hole=0.45,
    title="Marketplace Average MRP Share"
)

fig.update_traces(textinfo="percent+label")

fig.update_layout(
    height=550,
    title_x=0.30
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("🌳 Category → Catalog Treemap")

tree_df = filtered_df.dropna(subset=["Amazon MRP"])

fig = px.treemap(
    tree_df,
    path=["Category", "Catalog"],
    values="Amazon MRP",
    color="Amazon MRP",
    color_continuous_scale="Blues",
    title="Category and Catalog Analysis"
)

fig.update_layout(
    height=600,
    title_x=0.25
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("🌞 Category → Catalog → SKU")

sun_df = filtered_df.dropna(subset=["Amazon MRP"])

fig = px.sunburst(
    sun_df,
    path=["Category", "Catalog", "Sku"],
    values="Amazon MRP",
    color="Category",
    title="Category → Catalog → SKU"
)

fig.update_layout(
    height=650,
    title_x=0.25
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("📋 Filtered Pricing Analysis Data")

st.dataframe(
    filtered_df,
    use_container_width=True,
    height=450
)

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    "⬇ Download Filtered Report",
    csv,
    "May_2022_Filtered.csv",
    "text/csv"
)

st.markdown("---")

st.caption(
    "📌 Developed by Pooja | Pricing Analysis Dashboard | Streamlit + Python + Plotly"
)

st.caption(
    f"📌 Developed by Pooja | Last Updated: {datetime.now().strftime('%d-%m-%Y')}"
)