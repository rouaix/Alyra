import plotly.express as px

def plot_price_line(df):
    df_pandas = df.to_pandas()
    return px.line(
        df_pandas, 
        x="Date", 
        y=["Open","Close"], 
        title="Prix d'ouverture et de fermeture", 
        labels={"Value": "Prix", "variable": "Type de prix"})

def plot_volume_bar(df):
    df_pandas = df.to_pandas()
    return px.bar(
        df_pandas, 
        x="Date", 
        y="Volume", 
        title="Volume échangé", 
    )
