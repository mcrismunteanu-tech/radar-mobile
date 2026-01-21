# ... (partea de sus ramane la fel pana la data.append)
                vol_mil = hist['Volume'].sum() / 1_000_000  # Volum total azi in milioane
                v_min = hist['Volume'].iloc[-1]             # Volumul pe ultimul minut
                
                data.append({
                    "Simbol": symbol, 
                    "Pret": f"${cp:.2f}", 
                    "Pancent": f"{pc:+.2f}%", 
                    "Status": status, 
                    "color": color,
                    "VolTotal": f"{vol_mil:.1f}M",
                    "VolMin": f"{v_min:,}"
                })
# ... (in zona de afisare jos)
        for s in stocks:
            col1, col2 = st.columns([1, 2])
            with col1:
                st.markdown(f"**{s['Simbol']}**\n{s['Pret']}\n<br><small>Vol: {s['VolTotal']}</small>", unsafe_allow_html=True)
            with col2:
                st.markdown(f"<div style='text-align:right; color:{s['color']}; font-size:18px; font-weight:bold;'>{s['Status']}<br>{s['Pancent']}</div><div style='text-align:right; font-size:10px; color:gray;'>V/min: {s['VolMin']}</div>", unsafe_allow_html=True)
            st.write("---")
