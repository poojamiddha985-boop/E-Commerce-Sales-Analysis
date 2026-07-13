import streamlit as st

st.set_page_config(
    page_title="Business Analytics Dashboard",
    page_icon="📈",
    layout="wide"
)

# ================= CSS =================

st.markdown("""
<style>

.main{
background:#0E1117;
}

h1{
color:white;
text-align:center;
}

h3{
color:#FFD700;
}

div[data-testid="metric-container"]{
background:#1e293b;
padding:20px;
border-radius:15px;
border:1px solid #2563EB;
}

</style>
""", unsafe_allow_html=True)

# ================= Banner =================

st.markdown("""
<div style="
background:linear-gradient(90deg,#0F4C81,#2563EB);
padding:30px;
border-radius:15px;
text-align:center;
">

<h1>📊 E-Commerce Sales Analysis</h1>

<h4 style="color:white;">
Interactive Business Dashboards using Streamlit • Python • Plotly
</h4>

</div>
""", unsafe_allow_html=True)

st.write("")

# ================= Project Info =================

st.header("📖 Project Overview")

st.write("""
This project is developed using **Python**, **Streamlit**, **Pandas**, and **Plotly**.

The application contains **5 professional dashboards** to analyze different business datasets.

✔ Amazon Sales 

✔ International Sales 

✔ Sales Report 
         
✔ Pricing Analysis
         
✔ Marketplace Pricing

""")

st.write("---")

st.header("🎯 Project Objective")

st.info("""
Analyze business datasets to identify trends, monitor KPIs,
visualize sales performance, and support better business decisions
through interactive dashboards.
""")

st.write("---")
# ================= Dashboard Cards =================

st.header("📊 Our Dashboard")

col1, col2 = st.columns(2)

with col1:

    st.info("""
### 🛒 Amazon Sales 

✅ KPI Cards

✅ Monthly Sales Trend

✅ Category Analysis

✅ Region Analysis

✅ Profit Analysis

✅ Interactive Charts

✅ Download Report
""")

    st.success("""
### 🌍 International Sales

✅ KPI Cards

✅ Monthly Sales Trend

✅ Customer Analysis

✅ SKU Analysis

✅ Style Analysis

✅ Size Analysis

✅ Interactive Charts

✅ Download Report
""")

    st.warning("""
### 📦 Sales Report 

✅ Sales Analysis

✅ KPI Cards

✅ Category-wise Stock

✅ Top 10 SKU

✅ Size Analysis

✅ Color Analysis

✅ Treemap

✅ Sunburst Chart

✅ Interactive Charts

✅ Download Report
""")

with col2:

    st.error("""
### 📅 Pricing Analysis

✅ May 2022 Sales Report
             
✅ KPI Cards

✅ Daily Sales Analysis

✅ Product-wise Sales

✅ Customer Analysis

✅ Category Analysis

✅ Monthly Trend

✅ Interactive Charts

✅ Download Report
""")

    st.success("""
### 💰 Marketplace Pricing

✅ KPI Cards

✅ Revenue Analysis

✅ Expense Analysis

✅ Net Profit

✅ Profit vs Loss

✅ Monthly Analysis

✅ Financial Insights

✅ Interactive Charts

✅ Download Report
""")
    
# ================= Technologies =================

st.write("---")

st.header("🛠 Technologies Used")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div style="background:#1e293b;padding:20px;border-radius:15px;
    border:1px solid #3b82f6;text-align:center;">
        <h3 style="color:white;">🐍 Python</h3>
        <p style="font-size:18px;color:#00E5FF;">Version 3.x</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style="background:#1e293b;padding:20px;border-radius:15px;
    border:1px solid #3b82f6;text-align:center;">
        <h3 style="color:white;">📊 Streamlit</h3>
        <p style="font-size:18px;color:#00E5FF;">Latest</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div style="background:#1e293b;padding:20px;border-radius:15px;
    border:1px solid #3b82f6;text-align:center;">
        <h3 style="color:white;">📈 Plotly</h3>
        <p style="font-size:18px;color:#00E5FF;">Express</p>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div style="background:#1e293b;padding:20px;border-radius:15px;
    border:1px solid #3b82f6;text-align:center;">
        <h3 style="color:white;">🐼 Pandas</h3>
        <p style="font-size:18px;color:#00E5FF;">Data Analysis</p>
    </div>
    """, unsafe_allow_html=True)

# ================= Navigation =================

st.write("---")

st.header("🚀 Dashboard Navigation")

st.markdown("""
### Open dashboards from the left sidebar

🛒 Amazon Sales 

🌍 International Sales 

📦 Sales Report 

📅 Pricing Analysis

💰 Marketplace Pricing
""")

# ================= Footer =================

st.write("---")

st.markdown("""
<div style="
background:linear-gradient(90deg,#0F4C81,#2563EB);
padding:25px;
border-radius:15px;
text-align:center;
">

<h2 style="color:white;">📊 E-Commerce Sales Analysis Dashboard</h2>

<p style="color:white;font-size:18px;">
🛒 Amazon Sales | 🌍 International Sales | 📦 Sales Report
</p>

<p style="color:white;font-size:18px;">
📅 Pricing Analysis | 💰 Marketplace Pricing
</p>

<p style="color:white;">
Developed by <b>Pooja </b><br>
Python • Streamlit • Plotly • Pandas
</p>

</div>
""", unsafe_allow_html=True)
