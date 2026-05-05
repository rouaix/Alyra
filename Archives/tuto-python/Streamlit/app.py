# pip install streamlit
# pip install kagglehub
# pip install polars
# pip install plotly

# .venv/Scripts/activate
# streamlit run app.py


import streamlit as st
from data.downloader import download_dataset
from data.loader import list_cryptos, load_crypto_data
from utils.helpers import filter_date_range
from viz.charts import plot_price_line, plot_volume_bar

st.set_page_config("Crypto Dashboard", layout="wide")

data_path =download_dataset()
cryptos = list_cryptos(data_path)
selected_crypto = st.sidebar.selectbox("Crypto", cryptos)

df = load_crypto_data(data_path, selected_crypto)

# Filtrage par date
date_range = st.sidebar.date_input("Plage de dates", value=[df["Date"].min(), df["Date"].max()])
df = filter_date_range(df, date_range)

st.title(f"Analyse de {selected_crypto.replace('.csv', '')}")
st.plotly_chart(plot_price_line(df), use_container_width=True)
st.plotly_chart(plot_volume_bar(df), use_container_width=True)