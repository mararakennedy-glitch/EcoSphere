import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(page_title="Ecosystem Economy Dashboard", page_icon="💰", layout="wide")

DATA_DIR = Path(__file__).parent.parent / "data"

'''
# 💰 Ecosystem Economy Dashboard
This is what makes EcoSphere City unique.
Discover the hidden economic value of nature — the millions of pounds saved every year
by trees, wetlands, green spaces, and urban vegetation.
'''

st.divider()

@st.cache_data
def load_ecosystem_values():
    return pd.read_csv(DATA_DIR / "ecosystem_values.csv")

df = load_ecosystem_values()
total = df["annual_value_million"].sum()

st.subheader("Annual Economic Value of Ecosystem Services — Greenfield City")
st.caption("Estimated annual contribution of nature to city wellbeing and the local economy.")

c1, c2 = st.columns([2, 1])
with c1:
    st.bar_chart(df.set_index("service")["annual_value_million"])
with c2:
    st.metric("Total Annual Value", f"£{total:.1f} million")
    ''
    st.dataframe(
        df[["service", "annual_value_million"]].rename(
            columns={"service": "Ecosystem Service", "annual_value_million": "£M / year"}
        ),
        use_container_width=True,
        hide_index=True,
    )

st.divider()
st.subheader("What Each Service Does")

for _, row in df.iterrows():
    st.info(f"**{row['service']}** — £{row['annual_value_million']:.1f}M per year\n\n{row['description']}")

st.divider()
st.subheader("What Puts These Values at Risk?")

c1, c2 = st.columns(2)
with c1:
    st.error("**Urban sprawl** removes green space, cutting cooling, air quality, and wellbeing services.")
    st.error("**Impermeable surfaces** (roads, car parks) eliminate wetland flood buffering, increasing damage costs.")
with c2:
    st.error("**Pollution** degrades ecosystem health, reducing the services nature provides to the city.")
    st.error("**Climate change** threatens all services through temperature extremes and unpredictable rainfall.")

st.info(
    "**City planners and businesses can use these figures to justify investment in green infrastructure.** "
    "It is almost always cheaper to protect or restore an ecosystem service than to replace it with an engineered solution."
)

st.divider()
st.subheader("Compare with Engineering Alternatives")
st.caption("What would it cost to replace these services with built infrastructure?")

alternatives = pd.DataFrame({
    "Ecosystem Service": ["Wetlands (Flood Control)", "Trees (Cooling)", "Green Spaces (Wellbeing)", "Urban Vegetation (Air Quality)"],
    "Nature-based value (£M/yr)": [5.4, 2.1, 8.2, 3.1],
    "Engineering replacement cost (£M/yr)": [22.0, 8.5, 35.0, 12.0],
})
alternatives["Saving from nature (£M/yr)"] = (
    alternatives["Engineering replacement cost (£M/yr)"] - alternatives["Nature-based value (£M/yr)"]
)
st.dataframe(alternatives, use_container_width=True, hide_index=True)
