import streamlit as st
import yfinance as yf
import pandas as pd
import time

st.set_page_config(page_title="Radar Scalping Mobile PRO", layout="centered")

st.markdown("""
    <style>
    .main { background-color: #0e1117; }
    .stMetric { background-color: #161b22; border-radius: 10px; padding: 10px; border: 1px solid #30363d; }
    [data-testid="stMetricValue"] { font-size: 24px !important; color: #58a6ff; }
    </style>
    """, unsafe_allow_html=True)

WATCHLIST = ["NVDA", "MU", "TSLA", "AAPL", "AMZN", "MSFT", "AMD", "META"]

def get_data():
    try:
        qqq = yf.Ticker("QQQ").history(period="2d", interval="1m")
        q_now = qqq['Close'].iloc[-1]
        q_prev = qqq['Open'].iloc[0]
        q_pct = ((q_now - q_prev) / q_prev) * 100
        
        data = []
        for symbol in WATCHLIST:
            t = yf.Ticker(symbol)
            hist = t.history(period="1d", interval="1m")
            if not hist.empty:
                cp = hist['Close'].iloc[-1]
                op = t.history(period="1d")['Open'].iloc[0]
                pc = ((cp - op) / op) * 100
                
                # ATENTIE LA ALINIERE AICI:
                vol_mil = hist['Volume'].sum() / 1_000_000
                v_min = int(hist['Volume'].iloc[-1])
                avg_vol = hist['Volume'].mean()
                
                is_buying = hist['Close'].iloc[-1] >= hist['Open'].iloc[-1]
                v_color = "#00ff00" if is_buying else "#ff4444"
                
                status = "NORMAL"
                color = "gray"
                if v_min > avg_vol * 1.5:
                    if pc > 0.5: status = "🚀 BUY ALERT"; color = "#00ff00"
                    elif pc < -0.5: status = "📉 SHORT ALERT"; color = "#ff4444"
                
                data.append({
                    "Simbol": symbol, "Pret": f"${cp:.2f}", "Pancent": f"{pc:+.2f}%", 
                    "Status": status, "color": color, "VolTotal": f"{vol_mil:.1f}M",
                    "VolMin": f"{v_min:,}", "v_color": v_color
                })
        return q_now, q_pct, data
    except Exception as e:
        return 0, 0, []

st.title("📱 Scalp Radar Pro")
placeholder = st.empty()

while True:
    q_price, q_pct, stocks = get_data()
    with placeholder.container():
        st.metric("NASDAQ 100 (QQQ)", f"${q_price:.2f}", f"{q_pct:+.2f}%")
        st.write("---")
        for s in stocks:
            col1, col2 = st.columns([1, 2])
            with col1:
                st.markdown(f"**{s['Simbol']}**\n{s['Pret']}\n<br><small style='color:gray;'>Azi: {s['VolTotal']}</small>", unsafe_allow_html=True)
            with col2:
                st.markdown(f"<div style='text-align:right; color:{s['color']}; font-size:18px; font-weight:bold;'>{s['Status']}<br>{s['Pancent']}</div><div style='text-align:right; font-size:11px; color:{s['v_color']};'>V/min: {s['VolMin']}</div>", unsafe_allow_html=True)
            st.write("---")
    time.sleep(3)
