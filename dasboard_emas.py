import streamlit as st
import pandas as pd
import yfinance as yf
from fredapi import Fred
import os
import plotly.express as px

# Judul
st.title("📊 Dashboard Emas: XAU/USD, CPI, PPI, ETF")

# Ambil API key FRED dari secrets
FRED_API_KEY = os.getenv("FRED_API_KEY", None)

if not FRED_API_KEY:
    st.error("❌ API Key FRED belum diset. Silakan tambahkan di Streamlit Secrets.")
else:
    fred = Fred(api_key=FRED_API_KEY)

    # Ambil data CPI dan PPI
    cpi_data = fred.get_series('CPIAUCSL').to_frame(name='CPI')
    ppi_data = fred.get_series('PPIACO').to_frame(name='PPI')

    # Gabungkan data CPI & PPI
    data_inflasi = pd.concat([cpi_data, ppi_data], axis=1)
    data_inflasi.index = pd.to_datetime(data_inflasi.index)

    # Tampilkan grafik CPI & PPI
    st.subheader("📈 CPI & PPI (Data FRED)")
    fig_inflasi = px.line(
        data_inflasi, 
        x=data_inflasi.index, 
        y=['CPI', 'PPI'], 
        title="CPI & PPI Over Time"
    )
    st.plotly_chart(fig_inflasi)

# Ambil data harga emas (XAU/USD)
st.subheader("💰 Harga XAU/USD (Gold Spot)")
xauusd = yf.download("XAUUSD=X", period="1y", interval="1d")
fig_gold = px.line(xauusd, x=xauusd.index, y='Close', title="Harga Emas (USD)")
st.plotly_chart(fig_gold)

# Ambil data ETF emas (GLD & IAU)
st.subheader("📦 ETF Emas (GLD & IAU)")
gld = yf.download("GLD", period="1y", interval="1d")['Close']
iau = yf.download("IAU", period="1y", interval="1d")['Close']
etf_df = pd.DataFrame({'GLD': gld, 'IAU': iau})
fig_etf = px.line(etf_df, x=etf_df.index, y=['GLD', 'IAU'], title="Harga ETF Emas")
st.plotly_chart(fig_etf)

st.info("💡 Data diambil dari Yahoo Finance & FRED API. Gunakan ini untuk memantau tren emas, inflasi, dan ETF.")
