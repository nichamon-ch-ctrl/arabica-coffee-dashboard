from pathlib import Path
import pandas as pd
import streamlit as st

base = Path(__file__).resolve().parent
st.title("ราคาเมล็ดกาแฟอาราบิก้า")
st.caption("ราคาอ้างอิงกาแฟ IMF แปลงด้วยอัตราแลกเปลี่ยน EXTHUS ผ่าน FRED · บาทต่อปอนด์")
data = pd.read_csv(base / "coffee_prepared.csv", parse_dates=["Date"]).set_index("Date")
year = st.selectbox("เลือกปี", ["ทุกปี"] + sorted(data.Year.unique().tolist()))
view = data if year == "ทุกปี" else data[data.Year == year]
st.metric("ราคาเฉลี่ยของช่วงที่เลือก (บาท/ปอนด์)", f"{view.Price.mean():.2f}")
st.line_chart(view.Price)
st.subheader("การเปลี่ยนแปลงรายเดือน (%)")
st.bar_chart(view.ChangePct)
st.subheader("ราคาจริงและค่าพยากรณ์ปี 2025")
st.line_chart(pd.read_csv(base / "test_predictions.csv", index_col=0, parse_dates=True))
st.dataframe(pd.read_csv(base / "metrics.csv",index_col=0))
forecast = pd.read_csv(base / "forecast.csv").iloc[0]
st.metric("ค่าพยากรณ์มกราคม 2026 ณ สิ้นปี 2025", f"{forecast.Forecast:.2f}")
st.caption(f"วิธีพยากรณ์ {forecast.Model}")
