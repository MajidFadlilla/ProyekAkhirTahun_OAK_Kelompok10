from pathlib import Path
import streamlit as st

st.set_page_config(page_title="FraudGuard", layout="wide")
st.title("FraudGuard: Hardware Defender")
st.caption("Kelompok 10 OAK · SD B")

st.iframe(Path(__file__).parent / "index.html", height=900)
