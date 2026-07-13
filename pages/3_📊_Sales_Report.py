import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

st.set_page_config(
    page_title="Sales Report Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>

/* Main Background */
.main {
    background-color: #0E1117;
}

/* Main Title */
h1 {
    color: #00E5FF;
    text-align: center;
    font-weight: bold;
}

/* Section Headings */
h2, h3 {
    color: #FFD700;
    font-weight: bold;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #1C1C1C;
}

/* KPI Cards */
div[data-testid="metric-container"] {
    background: #1e293b;
    border: 1px solid #3b82f6;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0 5px 15px rgba(0,0,0,.35);
}

/* KPI Labels */
div[data-testid="metric-container"] label {
    color: white !important;
    font-size: 15px;
}

/* KPI Values */
div[data-testid="metric-container"] div {
    color: #00E5FF !important;
    font-weight: bold;
    font-size: 22px;
}

/* Buttons */
.stButton > button,
.stDownloadButton > button {
    width: 100%;
    background-color: #2563EB;
    color: white;
    border-radius: 10px;
    border: none;
    font-weight: bold;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background-color: #1D4ED8;
    color: white;
}

/* DataFrame */
[data-testid="stDataFrame"] {
    border-radius: 10px;
}

/* Horizontal Line */
hr {
    border: 1px solid #3b82f6;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<div style="
background: linear-gradient(90deg,#1E3A8A,#2563EB);
padding:20px;
border-radius:15px;
text-align:center;
margin-bottom:20px;
">

<h1 style="color:white;">
📊 Sales Report
</h1>

<p style="color:white;font-size:18px;">
Sales Performance Analysis & Business Insights using Python,Streamlit & Plotly
</p>

</div>
""", unsafe_allow_html=True)

df = pd.read_csv("data/Sales_Cleaned.csv")

st.sidebar.header("📌 Filters")

selected_category = st.sidebar.selectbox(
    "📂 Category",
    ["All"] + sorted(df["Category"].dropna().unique().tolist())
)

selected_size = st.sidebar.selectbox(
    "👕 Size",
    ["All"] + sorted(df["Size"].dropna().unique().tolist())
)

selected_color = st.sidebar.selectbox(
    "🎨 Color",
    ["All"] + sorted(df["Color"].dropna().unique().tolist())
)

st.sidebar.markdown("---")

st.sidebar.info("""
**📊 Sales Report Dashboard**

👩‍💻 Developed by **Pooja**

📊 Built with Streamlit + Plotly + Python
""")

filtered_df = df.copy()

if selected_category != "All":
    filtered_df = filtered_df[filtered_df["Category"] == selected_category]

if selected_size != "All":
    filtered_df = filtered_df[filtered_df["Size"] == selected_size]

if selected_color != "All":
    filtered_df = filtered_df[filtered_df["Color"] == selected_color]

filtered_df["Stock"] = pd.to_numeric(filtered_df["Stock"], errors="coerce")

st.markdown("---")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric(
        "📦 Total Stock",
        f"{int(filtered_df['Stock'].sum()):,}"
    )

with col2:
    st.metric(
        "🏷️ Total SKU",
        filtered_df["SKU Code"].nunique()
    )

with col3:
    st.metric(
        "📂 Categories",
        filtered_df["Category"].nunique()
    )

with col4:
    st.metric(
        "👕 Sizes",
        filtered_df["Size"].nunique()
    )

with col5:
    st.metric(
        "🎨 Colors",
        filtered_df["Color"].nunique()
    )

st.markdown("---")
st.subheader("📊 Category-wise Stock")

category_stock = (
    filtered_df.groupby("Category", as_index=False)["Stock"]
    .sum()
    .sort_values(by="Stock", ascending=False)
)

fig = px.bar(
    category_stock,
    x="Category",
    y="Stock",
    color="Stock",
    text="Stock",
    color_continuous_scale="Blues",
    title="Category-wise Stock"
)

fig.update_traces(
    textposition="outside"
)

fig.update_layout(
    height=500,
    title_x=0.30
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("🥧 Stock Distribution by Category")

fig = px.pie(
    category_stock,
    names="Category",
    values="Stock",
    hole=0.45,
    title="Category-wise Stock Distribution"
)

fig.update_traces(
    textinfo="percent+label"
)

fig.update_layout(
    height=500,
    title_x=0.30
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("🏷️ Top 10 SKU by Stock")

top_sku = (
    filtered_df.groupby("SKU Code", as_index=False)["Stock"]
    .sum()
    .sort_values(by="Stock", ascending=False)
    .head(10)
)

fig = px.bar(
    top_sku,
    x="Stock",
    y="SKU Code",
    orientation="h",
    text="Stock",
    color="Stock",
    color_continuous_scale="Viridis",
    title="Top 10 SKU by Stock"
)

fig.update_traces(textposition="outside")

fig.update_layout(
    height=550,
    title_x=0.30,
    yaxis=dict(categoryorder="total ascending")
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("👕 Size-wise Stock")

size_stock = (
    filtered_df.groupby("Size", as_index=False)["Stock"]
    .sum()
    .sort_values(by="Stock", ascending=False)
)

fig = px.bar(
    size_stock,
    x="Size",
    y="Stock",
    color="Stock",
    text="Stock",
    color_continuous_scale="Plasma",
    title="Size-wise Stock"
)

fig.update_traces(textposition="outside")

fig.update_layout(
    height=500,
    title_x=0.30
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("🎨 Color-wise Stock")

color_stock = (
    filtered_df.groupby("Color", as_index=False)["Stock"]
    .sum()
    .sort_values(by="Stock", ascending=False)
)

fig = px.bar(
    color_stock,
    x="Color",
    y="Stock",
    color="Stock",
    text="Stock",
    color_continuous_scale="Turbo",
    title="Color-wise Stock"
)

fig.update_traces(textposition="outside")

fig.update_layout(
    height=550,
    title_x=0.30
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("📍 Stock vs Size")

fig = px.scatter(
    filtered_df,
    x="Size",
    y="Stock",
    color="Category",
    size="Stock",
    hover_data=["SKU Code", "Color"],
    title="Stock Distribution by Size"
)

fig.update_layout(
    height=550,
    title_x=0.25
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("🌳 Category & Color Treemap")

fig = px.treemap(
    filtered_df,
    path=["Category", "Color"],
    values="Stock",
    color="Stock",
    color_continuous_scale="Blues",
    title="Category → Color Stock Distribution"
)

fig.update_layout(
    height=600,
    title_x=0.30
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("🌞 Category → Size → Color")

fig = px.sunburst(
    filtered_df,
    path=["Category", "Size", "Color"],
    values="Stock",
    color="Category",
    title="Stock Distribution by Category, Size & Color"
)

fig.update_layout(
    height=650,
    title_x=0.25
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("📋Filtered Sales Report Data")

st.dataframe(
    filtered_df,
    use_container_width=True,
    height=450
)

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Filtered Data",
    data=csv,
    file_name="Filtered_Inventory.csv",
    mime="text/csv"
)

st.markdown("---")

st.caption(
    "📌 Developed by Pooja | Sales Report Dashboard | Streamlit + Python + Plotly"
)

st.caption(
    f"📌 Developed by Pooja | Last Updated: {datetime.now().strftime('%d-%m-%Y')}"
)