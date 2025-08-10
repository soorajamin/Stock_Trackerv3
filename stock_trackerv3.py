import streamlit as st
import yfinance as yf
import pandas as pd

st.title("📈 Stock Tracker")

ticker = st.text_input("Enter stock ticker symbol:", "AAPL")
if ticker:
    data = yf.download(ticker, period="1y")
    st.line_chart(data["Close"])
