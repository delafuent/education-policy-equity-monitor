from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="Education Policy & Equity Monitor",layout="wide")
st.title("Education Policy & Equity Monitor")
st.caption("Independent research prototype • descriptive evidence, not causal evaluation")
p=Path("data/outcomes.csv")
if not p.exists():
    st.warning("Seed data only: run extract.py to retrieve the country snapshots.")
    p=Path("data/seed.csv")
df=pd.read_csv(p)
countries=st.multiselect("Countries",sorted(df.country.unique()),default=sorted(df.country.unique()))
subject=st.selectbox("Subject",["mathematics","reading","science"])
d=df[df.country.isin(countries)].sort_values("year")
st.metric("Countries with observations",f"{df.country.nunique()} / 38")
st.plotly_chart(px.line(d,x="year",y=subject,color="country",markers=True,title="PISA mean scores"),use_container_width=True)
st.dataframe(d,hide_index=True)
st.subheader("Documented policies")
p=Path("data/policies.csv")
if p.exists():
    pol=pd.read_csv(p)
    st.dataframe(pol[pol.country.isin(countries)],hide_index=True)
else:
    st.info("Run the extraction script to populate the policy inventory.")
st.caption("Policy dates do not establish exposure. No causal inference or significance testing is performed.")
