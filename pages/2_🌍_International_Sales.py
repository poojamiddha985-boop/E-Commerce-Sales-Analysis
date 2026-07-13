import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

st.set_page_config(
    page_title="International Sales Dashboard",
    page_icon="🌍",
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

/* Download Button */
.stDownloadButton > button {
    width: 100%;
    background-color: #2563EB;
    color: white;
    border-radius: 10px;
    font-weight: bold;
}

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
background: linear-gradient(90deg,#0F4C81,#00B4D8);
padding:20px;
border-radius:15px;
text-align:center;
margin-bottom:20px;
">

<h1 style="color:white;">
🌍 International Sales Dashboard
</h1>

<p style="color:white;font-size:18px;">
Analyze International Sales Performance using Python, Streamlit & Plotly
</p>

</div>
""", unsafe_allow_html=True)

df = pd.read_csv("data/International_Sales_Cleaned.csv")

st.sidebar.header("📌 Filters")

selected_customer = st.sidebar.selectbox(
    "👤 Select Customer",
    ["All"] + sorted(df["CUSTOMER"].dropna().unique().tolist())
)

selected_month = st.sidebar.selectbox(
    "📅 Select Month",
    ["All"] + sorted(df["Months"].dropna().unique().tolist())
)

selected_size = st.sidebar.selectbox(
    "👕 Select Size",
    ["All"] + sorted(df["Size"].dropna().unique().tolist())
)


filtered_df = df.copy()

if selected_customer != "All":
    filtered_df = filtered_df[
        filtered_df["CUSTOMER"] == selected_customer
    ]

if selected_month != "All":
    filtered_df = filtered_df[
        filtered_df["Months"] == selected_month
    ]

if selected_size != "All":
    filtered_df = filtered_df[
        filtered_df["Size"] == selected_size
    ]

st.sidebar.markdown("---")

st.sidebar.info("""
**🌍 International Sales Dashboard**

👩‍💻 Developed by **Pooja**

📊 Streamlit + Plotly + Python
""")

# Convert numeric columns
filtered_df["GROSS AMT"] = pd.to_numeric(filtered_df["GROSS AMT"], errors="coerce")
filtered_df["PCS"] = pd.to_numeric(filtered_df["PCS"], errors="coerce")
filtered_df["RATE"] = pd.to_numeric(filtered_df["RATE"], errors="coerce")

st.markdown("---")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric(
        "💰 Total Sales",
        f"₹ {filtered_df['GROSS AMT'].sum():,.2f}"
    )

with col2:
    st.metric(
        "📦 Total PCS",
        f"{int(filtered_df['PCS'].sum()):,}"
    )

with col3:
    st.metric(
        "👤 Customers",
        filtered_df["CUSTOMER"].nunique()
    )

with col4:
    st.metric(
        "💵 Avg Rate",
        f"₹ {filtered_df['RATE'].mean():,.2f}"
    )

with col5:
    st.metric(
        "👕 Styles",
        filtered_df["Style"].nunique()
    )

st.markdown("---")
st.subheader("📈 Monthly Sales Trend")

monthly_sales = (
    filtered_df.groupby("Months", as_index=False)["GROSS AMT"]
    .sum()
)

# Correct month order
month_order = [
    "Jun-21","Jul-21","Aug-21","Sep-21",
    "Oct-21","Nov-21","Dec-21",
    "Jan-22","Feb-22","Mar-22","Apr-22","May-22"
]

monthly_sales["Months"] = pd.Categorical(
    monthly_sales["Months"],
    categories=month_order,
    ordered=True
)

monthly_sales = monthly_sales.sort_values("Months")

fig = px.line(
    monthly_sales,
    x="Months",
    y="GROSS AMT",
    markers=True,
    title="Monthly Gross Sales"
)

fig.update_traces(
    line=dict(width=4),
    marker=dict(size=8)
)

fig.update_layout(
    height=500,
    xaxis_title="Month",
    yaxis_title="Gross Amount (₹)",
    title_x=0.3
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("🏆 Top 10 Customers by Sales")

top_customers = (
    filtered_df.groupby("CUSTOMER", as_index=False)["GROSS AMT"]
    .sum()
    .sort_values(by="GROSS AMT", ascending=False)
    .head(10)
)

fig = px.bar(
    top_customers,
    x="GROSS AMT",
    y="CUSTOMER",
    orientation="h",
    text="GROSS AMT",
    color="GROSS AMT",
    color_continuous_scale="Blues",
    title="Top 10 Customers by Gross Sales"
)

fig.update_traces(
    texttemplate="₹ %{text:,.0f}",
    textposition="outside"
)

fig.update_layout(
    height=550,
    yaxis=dict(categoryorder="total ascending"),
    xaxis_title="Gross Amount (₹)",
    yaxis_title="Customer",
    title_x=0.25
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("👕 Style-wise Sales Analysis")

style_sales = (
    filtered_df.groupby("Style", as_index=False)["GROSS AMT"]
    .sum()
    .sort_values(by="GROSS AMT", ascending=False)
)

fig = px.bar(
    style_sales,
    x="Style",
    y="GROSS AMT",
    text="GROSS AMT",
    color="GROSS AMT",
    color_continuous_scale="Blues",
    title="Style-wise Gross Sales"
)

fig.update_traces(
    texttemplate="₹ %{text:,.0f}",
    textposition="outside"
)

fig.update_layout(
    height=500,
    xaxis_title="Style",
    yaxis_title="Gross Amount (₹)",
    title_x=0.30
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("🥧 Sales Distribution by Size")

size_pie = (
    filtered_df.groupby("Size", as_index=False)["GROSS AMT"]
    .sum()
)

fig = px.pie(
    size_pie,
    names="Size",
    values="GROSS AMT",
    hole=0.45,
    title="Sales Distribution by Size"
)

fig.update_traces(
    textposition="inside",
    textinfo="percent+label"
)

fig.update_layout(
    height=500,
    title_x=0.30
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("🏷️ Top 10 SKU by Sales")

top_sku = (
    filtered_df.groupby("SKU", as_index=False)["GROSS AMT"]
    .sum()
    .sort_values(by="GROSS AMT", ascending=False)
    .head(10)
)

fig = px.bar(
    top_sku,
    x="GROSS AMT",
    y="SKU",
    orientation="h",
    text="GROSS AMT",
    color="GROSS AMT",
    color_continuous_scale="Tealgrn",
    title="Top 10 SKU by Gross Sales"
)

fig.update_traces(
    texttemplate="₹ %{text:,.0f}",
    textposition="outside"
)

fig.update_layout(
    height=550,
    title_x=0.25,
    yaxis=dict(categoryorder="total ascending"),
    xaxis_title="Gross Amount (₹)",
    yaxis_title="SKU"
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("📦 Monthly PCS Trend")

monthly_pcs = (
    filtered_df.groupby("Months", as_index=False)["PCS"]
    .sum()
)

month_order = [
    "Jun-21","Jul-21","Aug-21","Sep-21",
    "Oct-21","Nov-21","Dec-21",
    "Jan-22","Feb-22","Mar-22","Apr-22","May-22"
]

monthly_pcs["Months"] = pd.Categorical(
    monthly_pcs["Months"],
    categories=month_order,
    ordered=True
)

monthly_pcs = monthly_pcs.sort_values("Months")

fig = px.line(
    monthly_pcs,
    x="Months",
    y="PCS",
    markers=True,
    title="Monthly PCS Sold"
)

fig.update_traces(
    mode="lines+markers",
    line=dict(width=4),
    marker=dict(size=9)
)

fig.update_layout(
    height=500,
    title_x=0.30,
    xaxis_title="Month",
    yaxis_title="PCS Sold"
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("📍 Rate vs Gross Amount")

fig = px.scatter(
    filtered_df,
    x="RATE",
    y="GROSS AMT",
    color="Size",
    hover_data=["CUSTOMER", "Style", "SKU"],
    title="Rate vs Gross Amount by Size"
)

fig.update_layout(
    height=550,
    title_x=0.25,
    xaxis_title="Rate (₹)",
    yaxis_title="Gross Amount (₹)"
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("📋 Filtered International Sales Data")

st.dataframe(
    filtered_df,
    use_container_width=True,
    height=450
)

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Filtered Data",
    data=csv,
    file_name="International_Sales_Filtered.csv",
    mime="text/csv"
)

st.markdown("---")

st.caption(
    "📌 Developed by Pooja | International Sales Dashboard | Streamlit + Python + Plotly"
)

st.caption(
    f"📌 Developed by Pooja | Last Updated: {datetime.now().strftime('%d-%m-%Y')}"
)