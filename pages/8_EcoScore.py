import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(page_title="EcoScore", page_icon="⭐", layout="wide")

DATA_DIR = Path(__file__).parent.parent / "data"

'''
# ⭐ EcoScore
Every neighbourhood receives a sustainability score based on five dimensions:
water efficiency, waste circularity, climate resilience, sustainable behaviour, and ecosystem contributions.
'''

st.divider()

DIMENSIONS = ["water_efficiency", "waste_circularity", "climate_resilience",
              "sustainable_behaviour", "ecosystem_contributions"]
LABELS = ["Water Efficiency", "Waste Circularity", "Climate Resilience",
          "Sustainable Behaviour", "Ecosystem Contributions"]

@st.cache_data
def load_neighbourhoods():
    df = pd.read_csv(DATA_DIR / "neighbourhoods.csv")
    df["ecoscore"] = df[DIMENSIONS].mean(axis=1).round(1)
    return df

df = load_neighbourhoods()

selected = st.selectbox("Select a neighbourhood", df["name"].tolist())
row = df[df["name"] == selected].iloc[0]

col1, col2 = st.columns([1, 2])

with col1:
    score = row["ecoscore"]
    if score >= 80:
        badge = "🟢 Excellent"
    elif score >= 65:
        badge = "🟡 Good"
    elif score >= 50:
        badge = "🟠 Developing"
    else:
        badge = "🔴 Needs Improvement"

    st.metric("Overall EcoScore", f"{score:.0f} / 100")
    st.caption(badge)
    ''
    for dim, label in zip(DIMENSIONS, LABELS):
        s = int(row[dim])
        dot = "🟢" if s >= 75 else "🟡" if s >= 50 else "🔴"
        st.write(f"{dot} **{label}**: {s} / 100")

with col2:
    dim_df = pd.DataFrame({"Dimension": LABELS, "Score": [int(row[d]) for d in DIMENSIONS]})
    st.bar_chart(dim_df.set_index("Dimension"))

st.divider()
st.subheader("All Neighbourhoods")

display = df[["name", "ecoscore"] + DIMENSIONS].copy()
display.columns = ["Neighbourhood", "EcoScore"] + LABELS
display = display.sort_values("EcoScore", ascending=False).reset_index(drop=True)
display.index += 1
st.dataframe(display, use_container_width=True)

st.divider()
st.subheader("What Each Dimension Measures")

explanations = {
    "Water Efficiency": "Household and business water consumption relative to city averages, investment in water recycling, and leak reduction.",
    "Waste Circularity": "Recycling rates, food waste composting participation, repair café attendance, and sharing economy engagement.",
    "Climate Resilience": "Urban green cover percentage, flood risk preparedness, renewable energy uptake, and building insulation standards.",
    "Sustainable Behaviour": "Active travel rates, local food purchasing, energy efficiency measures, and community participation in sustainability schemes.",
    "Ecosystem Contributions": "Tree canopy cover, biodiversity survey results, community growing spaces, and green or living roof coverage.",
}

for label, desc in explanations.items():
    st.info(f"**{label}**: {desc}")
