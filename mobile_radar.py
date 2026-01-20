import streamlit as st
import yfinance as yf
import pandas as pd
import time

# Configurare Pagina pentru Mobil
st.set_page_config(page_title="Radar Scalping Mobile", layout="centered")

st.markdown("""
    <style>
    .main { background-color: #0e1117; }
    .stMetric { background-color: #161b22; border-radius: 10px; padding: 15px; border: 1px solid #30363d; }
    [data-testid="stMetricValue"] { font-size: 28px !important; }
    </style>
    """, unsafe_allow_html=True)

# Watchlist
WATCHLIST = ["NVDA", "MU", "TSLA", "AAPL", "AMZN", "MSFT", "AMD", "META"]

def get_data():
    # Nasdaq (QQQ)
    qqq = yf.Ticker("QQQ").history(period="2d", interval="1m")
    q_now = qqq['Close'].iloc[-1]
    q_prev = qqq['Close'].iloc[0]
    q_pct = ((q_now - q_prev) / q_prev) * 100
    
    data = []
    for symbol in WATCHLIST:
        t = yf.Ticker(symbol)
        df = t.history(period="1d", interval="1m").tail(5)
        if not df.empty:
            cp = df['Close'].iloc[-1]
            op = t.history(period="1d")['Open'].iloc[0]
            pc = ((cp - op) / op) * 100
            vol = df['Volume'].iloc[-1]
            avg_vol = df['Volume'].mean()
            
            # Logica de Alerta
            status = "NORMAL"
            color = "gray"
            if vol > avg_vol * 2.5:
                if q_pct > 0 and pc > -0.5:
                    status = "🚀 BUY"
                    color = "#00ff00"
                elif q_pct < 0 and pc < 0.5:
                    status = "📉 SHORT"
                    color = "#ff4444"
            
            data.append({"Simbol": symbol, "Pret": f"${cp:.2f}", "Pancent": f"{pc:+.2f}%", "Status": status, "color": color})
    return q_now, q_pct, data

# Interfata Mobile
st.title("📱 Scalp Radar Pro")

placeholder = st.empty()

while True:
    q_price, q_pct, stocks = get_data()
    
    with placeholder.container():
        # Header Nasdaq fixat vizual
        col_q1, col_q2 = st.columns(2)
        col_q1.metric("NASDAQ (QQQ)", f"${q_price:.2f}", f"{q_pct:+.2f}%")
        
        st.write("---")
        
        # Lista actiuni format vertical pentru Note24
        for s in stocks:
            cols = st.columns([1, 1, 2])
            cols[0].markdown(f"**{s['Simbol']}**")
            cols[1].text(s['Pret'])
            # Status colorat
            cols[2].markdown(f"<span style='color:{s['color']}; font-weight:bold;'>{s['Status']} ({s['Pancent']})</span>", unsafe_allow_html=True)
            st.write("---")
            
    time.sleep(5) # Update la 5 secunde pentru a economisi baterie pe telefon