import streamlit as st
from pathlib import Path
import pandas as pd, numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
st.set_page_config(page_title="Income Z-Score Monitor",layout="wide")
st.title("📊 Income Z-Score Monitor")
st.caption("Income Z-Score Monitor | Retail analytics")
st.info("Why use it? Z-score measures how many standard deviations a value is from the mean. |Z| > 3 is a common screening rule, not a universal truth.")
up=st.file_uploader("Upload your CSV (optional)",type=["csv"])
@st.cache_data
def sample(): return pd.read_csv(Path(__file__).with_name("retail_customer_orders.csv"))
data=pd.read_csv(up) if up else sample()
if data.empty:
    st.error("The CSV contains no rows. Upload a non-empty dataset.")
    st.stop()
st.write("Business problem: Flag unusually high or low customer incomes using Z-score.")
st.write("How it works: inspect data → apply the technique → review/export the result.")
st.dataframe(data.head(10),width="stretch")
numeric_cols=data.select_dtypes(include="number").columns.tolist()
if not numeric_cols:
    st.error("The CSV must contain at least one numeric column.")
    st.stop()
col=st.selectbox("Numeric column",numeric_cols)
threshold=st.slider("Absolute Z-score threshold",1.0,5.0,3.0,.1)
s=data[col]; sd=s.std()
if not sd or pd.isna(sd): st.error("Cannot calculate Z-score: standard deviation is zero or missing."); st.stop()
z=(s-s.mean())/sd; flag=z.abs()>threshold
out=data.copy(); out["Z_score"]=z; out["Potential_outlier"]=flag
st.metric("Flagged rows",int(flag.sum()))
st.dataframe(out.loc[flag].sort_values("Z_score"))
st.download_button("Download Z-score report",out.to_csv(index=False).encode(),"zscore_report.csv")
