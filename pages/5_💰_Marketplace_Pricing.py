import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime


st.set_page_config(
    page_title="Marketplace Pricing Dashboard",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>

/* Main Page */
.main {
    background-color: #0E1117;
}

/* Dashboard Title */
h1 {
    color: #00E5FF;
    text-align: center;
    font-weight: bold;
}

/* Section Headings */
h2, h3 {
    color: #FFD700;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #1C1C1C;
}

/* Metric Cards */
div[data-testid="metric-container"] {
    background-color: #1F2937;
    border: 1px solid #3B82F6;
    padding: 15px;
    border-radius: 12px;
    box-shadow: 0px 3px 8px rgba(0,0,0,0.4);
}

/* Metric Labels */
div[data-testid="metric-container"] label {
    color: white !important;
}

/* Metric Values */
div[data-testid="metric-container"] div {
    color: #00E5FF !important;
    font-weight: bold;
}

/* Download Button */
.stDownloadButton>button {
    background-color: #2563EB;
    color: white;
    border-radius: 8px;
    font-weight: bold;
    width: 100%;
}

.stDownloadButton>button:hover {
    background-color: #1D4ED8;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<div style="
background:linear-gradient(90deg,#14532D,#16A34A);
padding:20px;
border-radius:15px;
text-align:center;
margin-bottom:20px;
">

<h1 style="color:white;">
💰 Marketplace Pricing
</h1>

<p style="color:white;font-size:18px;">
March 2021 Financial Performance Analysis using Python,Streamlit & Plotly
</p>

</div>
""", unsafe_allow_html=True)

df = pd.read_csv("data/Marketplace_Pricing_Cleaned.csv")

st.success("Dataset Loaded Successfully!")

st.sidebar.header("📌 Filters")

category = st.sidebar.selectbox(
    "Select Category",
    ["All"] + sorted(df["Category"].dropna().unique())
)

catalog = st.sidebar.selectbox(
    "Select Catalog",
    ["All"] + sorted(df["Catalog"].dropna().unique())
)

filtered_df = df.copy()

if category != "All":
    filtered_df = filtered_df[filtered_df["Category"] == category]

if catalog != "All":
    filtered_df = filtered_df[filtered_df["Catalog"] == catalog]

st.sidebar.markdown("---")

st.sidebar.info("""
**💰 Marketplace Pricing Dashboard**

👩‍💻 Developed by **Pooja**

📊 Built with Streamlit + Plotly + Python
""")

price_columns = [
    "TP 1",
    "TP 2",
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

for col in price_columns:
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
    st.metric("💰 Avg TP 1", f"₹ {filtered_df['TP 1'].mean():,.0f}")

with c4:
    st.metric("💵 Avg Amazon MRP", f"₹ {filtered_df['Amazon MRP'].mean():,.0f}")

st.markdown("---")
st.subheader("💰 TP 1 vs Amazon MRP")

comparison = pd.DataFrame({
    "Price Type": ["TP 1", "Amazon MRP"],
    "Average Price": [
        filtered_df["TP 1"].mean(),
        filtered_df["Amazon MRP"].mean()
    ]
})

fig = px.bar(
    comparison,
    x="Price Type",
    y="Average Price",
    text="Average Price",
    color="Average Price",
    color_continuous_scale="Viridis",
    title="Average TP 1 vs Amazon MRP"
)

fig.update_traces(
    texttemplate="₹ %{text:.0f}",
    textposition="outside"
)

fig.update_layout(
    height=500,
    title_x=0.30
)

st.plotly_chart(fig, use_container_width=True)

# Profit Margin
filtered_df["Profit Margin"] = (
    filtered_df["Amazon MRP"] - filtered_df["TP 1"]
)

st.markdown("---")
st.subheader("📊 Category-wise Average Profit Margin")

category_margin = (
    filtered_df.groupby("Category", as_index=False)["Profit Margin"]
    .mean()
    .sort_values(by="Profit Margin", ascending=False)
)

fig = px.bar(
    category_margin,
    x="Category",
    y="Profit Margin",
    color="Profit Margin",
    text="Profit Margin",
    color_continuous_scale="RdYlGn",
    title="Average Profit Margin by Category"
)

fig.update_traces(
    texttemplate="₹ %{text:.0f}",
    textposition="outside"
)

fig.update_layout(
    height=550,
    title_x=0.25
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("🏆 Top 10 Highest Margin Products")

top_margin = (
    filtered_df.sort_values("Profit Margin", ascending=False)
    .head(10)
)

fig = px.bar(
    top_margin,
    x="Profit Margin",
    y="Sku",
    orientation="h",
    color="Profit Margin",
    text="Profit Margin",
    color_continuous_scale="Turbo",
    title="Top 10 Products by Profit Margin"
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
st.subheader("📍 TP 1 vs Amazon MRP")

scatter_df = filtered_df.dropna(subset=["TP 1", "Amazon MRP"])

fig = px.scatter(
    scatter_df,
    x="TP 1",
    y="Amazon MRP",
    color="Category",
    hover_data=["Sku", "Catalog"],
    title="TP 1 vs Amazon MRP"
)

fig.update_layout(
    height=550,
    title_x=0.25
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("🥧 Average Price Distribution")

pie_df = pd.DataFrame({
    "Price Type": ["TP 1", "TP 2", "Amazon MRP"],
    "Average Price": [
        filtered_df["TP 1"].mean(),
        filtered_df["TP 2"].mean(),
        filtered_df["Amazon MRP"].mean()
    ]
})

fig_pie = px.pie(
    pie_df,
    names="Price Type",
    values="Average Price",
    hole=0.45,
    title="Average Price Distribution"
)

fig_pie.update_traces(textinfo="percent+label")

st.plotly_chart(
    fig_pie,
    use_container_width=True,
    key="profit_pie"
)

st.markdown("---")
st.subheader("🌳 Category → Catalog Treemap")

tree_df = filtered_df.dropna(subset=["Amazon MRP"])

fig_tree = px.treemap(
    tree_df,
    path=["Category", "Catalog"],
    values="Amazon MRP",
    color="Amazon MRP",
    color_continuous_scale="Viridis"
)

st.plotly_chart(
    fig_tree,
    use_container_width=True,
    key="profit_tree"
)

st.markdown("---")
st.subheader("🌞 Category → Catalog → SKU")

fig_sun = px.sunburst(
    tree_df,
    path=["Category", "Catalog", "Sku"],
    values="Amazon MRP",
    color="Category"
)

st.plotly_chart(
    fig_sun,
    use_container_width=True,
    key="profit_sun"
)

st.markdown("---")
st.subheader("📋 Filtered Marketplace Pricing Data")

st.dataframe(
    filtered_df,
    use_container_width=True,
    height=500
)

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇ Download Filtered Report",
    data=csv,
    file_name="Profit_Loss_Report.csv",
    mime="text/csv"
)

st.markdown("---")

st.caption(
    "📌 Developed by Pooja | Marketplace Pricing Dashboard | Streamlit + Python + Plotly"
)

st.caption(
    f"📌 Developed by Pooja | Last Updated: {datetime.now().strftime('%d-%m-%Y')}"
)