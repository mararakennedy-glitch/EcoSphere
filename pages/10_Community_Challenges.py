import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(page_title="Community Challenges", page_icon="🏆", layout="wide")

DATA_DIR = Path(__file__).parent.parent / "data"

'''
# 🏆 Community Challenges
Neighbourhoods compete to improve their EcoScores through real community actions.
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

df = load_neighbourhoods().sort_values("ecoscore", ascending=False).reset_index(drop=True)

st.subheader("🌱 June 2026 Challenge — Go Greener!")
st.markdown(
    "**Goal:** Improve your neighbourhood's EcoScore by 5 points this month. "
    "Five community actions, each targeting a different dimension."
)

st.divider()
st.subheader("Neighbourhood Leaderboard")

c1, c2 = st.columns([3, 2])
with c1:
    medals = {0: "🥇", 1: "🥈", 2: "🥉"}
    display = df[["name", "ecoscore"]].copy()
    display.insert(0, "Rank", [medals.get(i, f"{i+1}.") for i in range(len(display))])
    display.columns = ["Rank", "Neighbourhood", "EcoScore"]
    st.dataframe(display, use_container_width=True, hide_index=True)
with c2:
    st.bar_chart(df.set_index("name")["ecoscore"])

st.divider()
st.subheader("Community Actions That Count Towards This Month's Challenge")

actions = [
    ("💧", "Water Efficiency", "Install community water butts · fix leaky public taps · run a water audit", "+Water score"),
    ("♻️", "Waste Circularity", "Launch a composting scheme · open a repair café · start a sharing library", "+Waste score"),
    ("🌡️", "Climate Resilience", "Plant street trees · install green roofs · join a community solar co-op", "+Climate score"),
    ("🚲", "Sustainable Behaviour", "Organise a car-free day · create a safe cycling map · start a tool library", "+Behaviour score"),
    ("🦋", "Ecosystem Contributions", "Sow a wildflower meadow · put up bird and bat boxes · survey local wildlife", "+Ecosystem score"),
]

for icon, title, action, impact in actions:
    ca, cb, cc = st.columns([1, 5, 2])
    with ca:
        st.markdown(f"## {icon}")
    with cb:
        st.markdown(f"**{title}**  \n{action}")
    with cc:
        st.success(impact)

st.divider()
st.subheader("Simulate Your Neighbourhood's Progress")

neighbourhood = st.selectbox("Select your neighbourhood", df["name"].tolist())
row = df[df["name"] == neighbourhood].iloc[0]

st.caption("Tick the actions your community plans to take this month:")

water_act    = st.checkbox("Install community water butts and run a water audit (+3 Water Efficiency)")
compost_act  = st.checkbox("Launch a neighbourhood composting scheme (+5 Waste Circularity)")
trees_act    = st.checkbox("Plant 50+ new trees and install green roofs (+4 Climate Resilience, +3 Ecosystem)")
cycling_act  = st.checkbox("Organise a car-free day and publish a cycling map (+4 Sustainable Behaviour)")
wildlife_act = st.checkbox("Create a wildflower meadow and conduct a wildlife survey (+5 Ecosystem Contributions)")

new_water    = min(100, row["water_efficiency"]        + (3 if water_act else 0))
new_waste    = min(100, row["waste_circularity"]       + (5 if compost_act else 0))
new_climate  = min(100, row["climate_resilience"]      + (4 if trees_act else 0))
new_behaviour= min(100, row["sustainable_behaviour"]   + (4 if cycling_act else 0))
new_ecosystem= min(100, row["ecosystem_contributions"] + (3 if trees_act else 0) + (5 if wildlife_act else 0))

new_score = (new_water + new_waste + new_climate + new_behaviour + new_ecosystem) / 5
improvement = new_score - row["ecoscore"]

if improvement > 0:
    st.success(
        f"These actions would raise **{neighbourhood}**'s EcoScore from "
        f"**{row['ecoscore']:.0f}** to **{new_score:.1f}** (+{improvement:.1f} points)! "
        f"{'🎉 Challenge goal reached!' if improvement >= 5 else 'Keep adding actions to reach the 5-point goal.'}"
    )
else:
    st.info("Select community actions above to see how they improve your EcoScore this month.")
