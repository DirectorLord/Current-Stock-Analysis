# ===========================
# All team members in this project
# Mazen ahmed
# Mohamed bayoumi
# Zeyad mohamed 202206798
# Mohamed ibrahim 202206774
# ===========================

# ===========================
# to run the app in the browser type this in the terminal ->
# streamlit run my_script.py
# ===========================

# ==========================================
# 👨‍💻 Member 1: Mazen Ahmed (Backend Developer)
# ==========================================
import streamlit as st
import yfinance as yf
import plotly.express as px
import pandas as pd

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .sidebar .sidebar-content {
        background-color: #f0f2f6;
    }
    .stButton>button {
        background-color: #1f77b4;
        color: white;
        border-radius: 5px;
    }
    .stTextInput>div>div>input {
        border-radius: 5px;
    }
    .stSelectbox>div>div>select {
        border-radius: 5px;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<h1 class="main-header">📈 Stock Market Analysis System</h1>', unsafe_allow_html=True)
st.markdown("### Analyze stock performance with ease. Enter a stock symbol and select a time period to get started!")
# ===========================
# Stock symbols examples
# AAPL
# MSFT
# AMZN
# GOOGL
# META
# NVDA
# TSLA
# F
# AAL
# NFLX
# ===========================

# Sidebar for inputs
with st.sidebar:
    st.header("🔍 Search Parameters")
    symbol = st.text_input("Enter Stock Symbol (e.g., AAPL, MSFT):", placeholder="AAPL")
    st.info("**Note:** You can select a period from 1 day up to 1 year.")
    period = st.selectbox("Select Period:", ["1d", "7d", "1mo", "3mo", "6mo", "1y"], help="Choose the time range for analysis.")
    fetch_button = st.button("📊 Fetch Data", use_container_width=True)

# Main content
if fetch_button and symbol:
    try:
        with st.spinner("Fetching data..."):
            stock = yf.Ticker(symbol)
            data = stock.history(period=period)

        if data.empty:
            st.error("❌ Invalid stock symbol. Please check and try again.")
        else:
            # Data processing
            data = data[['Open', 'High', 'Low', 'Close', 'Volume']]
            data['Moving Average (5-day)'] = data['Close'].rolling(window=5).mean()
            data['Daily Change (%)'] = data['Close'].pct_change() * 100
            current_price = data['Close'].iloc[-1]

            st.success("✅ Data loaded successfully!")

            # Stock Information in columns
            info = stock.info
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Company Name", info.get('longName', 'N/A'))
            with col2:
                st.metric("Sector", info.get('sector', 'N/A'))
            with col3:
                st.metric("Current Price", f"${current_price:.2f}")

            st.divider()

            # Tabs for different views
            tab1, tab2 = st.tabs(["📈 Charts", "📋 Data Table"])

            with tab1:
                st.subheader("Stock Price & Moving Average")
                fig = px.line(
                    data.reset_index(),
                    x='Date',
                    y=['Close', 'Moving Average (5-day)'],
                    title=f"{symbol.upper()} Stock Price Analysis",
                    labels={'value': 'Price ($)', 'variable': 'Metric'}
                )
                fig.update_layout(
                    xaxis_title="Date",
                    yaxis_title="Price ($)",
                    legend_title="Legend"
                )
                st.plotly_chart(fig, use_container_width=True)

                # Additional chart: Volume
                st.subheader("Trading Volume")
                fig_vol = px.bar(
                    data.reset_index(),
                    x='Date',
                    y='Volume',
                    title=f"{symbol.upper()} Trading Volume",
                    labels={'Volume': 'Volume (shares)'}
                )
                st.plotly_chart(fig_vol, use_container_width=True)

            with tab2:
                st.subheader("Recent Stock Data")
                st.dataframe(data.tail(10), use_container_width=True)

    except Exception as e:
        st.error(f"❌ Error fetching data: {str(e)}")

elif fetch_button and not symbol:
    st.warning("⚠️ Please enter a stock symbol.")

# Footer
st.markdown("---")
st.markdown("**Team Members:** Mazen Ahmed, Mohamed Bayoumi, Zeyad Mohamed, Mohamed Ibrahim")
st.markdown("Built with ❤️ using Streamlit and Yahoo Finance")