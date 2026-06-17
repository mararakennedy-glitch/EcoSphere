import streamlit as st
import pandas as pd

st.set_page_config(page_title="City Simulation Engine", page_icon="🏙️", layout="wide")

'''
# 🏙️ City Simulation Engine
Test city policies before implementation.
The app estimates the environmental and economic outcomes of different policy combinations.

*"What if 30% of residents switched to public transport?"*
*"What if every new building harvested rainwater?"*
*"What if 50% of food waste was composted?"*
'''

st.divider()

st.caption("Greenfield City baseline: 150,000 residents · 500,000 t CO₂/yr · 15,000 ML water/yr · 150,000 t waste/yr")

col1, col2 = st.columns(2)

with col1:
    st.subheader("🚗 Transport")
    transport_shift = st.slider("% residents switching to public transport or active travel", 0, 80, 0)
    ev_pct = st.slider("% of vehicles that are electric", 0, 100, 10)

    st.subheader("🏗️ Buildings")
    rainwater_pct = st.slider("% of buildings with rainwater harvesting", 0, 100, 0)
    green_roofs_pct = st.slider("% of flat roofs converted to green roofs", 0, 100, 0)
    insulation_pct = st.slider("% of pre-2000 buildings retrofitted with insulation", 0, 100, 0)

with col2:
    st.subheader("♻️ Waste & Food")
    composting_pct = st.slider("% of food waste composted (baseline 15%)", 0, 100, 15)
    recycling_pct = st.slider("Recycling rate, % (baseline 42%)", 0, 100, 42)
    local_food_pct = st.slider("% of food purchased locally (baseline 10%)", 0, 100, 10)

    st.subheader("🌱 Green Infrastructure")
    trees_k = st.slider("New trees planted (thousands)", 0, 50, 0)
    solar_pct = st.slider("% of suitable rooftops with solar panels (baseline 5%)", 0, 100, 5)

# Baselines
B_CO2 = 500_000
B_TRANSPORT_CO2 = 200_000
B_WATER = 15_000
B_WASTE = 150_000
B_ENERGY_COST = 45_000_000

# CO₂ savings
saved_transport  = B_TRANSPORT_CO2 * (transport_shift / 100) * 0.70
saved_ev         = B_TRANSPORT_CO2 * (ev_pct / 100) * 0.28
saved_insulation = B_CO2 * 0.30 * (insulation_pct / 100) * 0.25
saved_local_food = B_CO2 * 0.10 * ((local_food_pct - 10) / 100) * 0.40
saved_solar      = B_CO2 * 0.20 * ((solar_pct - 5) / 100) * 0.50
saved_trees      = trees_k * 1000 * 0.021  # 21 kg CO₂/tree/yr
total_co2_saved  = max(0, saved_transport + saved_ev + saved_insulation + saved_local_food + saved_solar + saved_trees)
co2_pct = total_co2_saved / B_CO2 * 100

# Water savings (ML)
water_saved = B_WATER * (rainwater_pct / 100) * 0.08

# Waste diverted (tonnes)
waste_diverted = max(0, B_WASTE * ((composting_pct - 15) / 100) * 0.30 +
                     B_WASTE * ((recycling_pct - 42) / 100) * 0.50)

# Energy cost savings (£)
energy_saved = B_ENERGY_COST * (
    insulation_pct / 100 * 0.15 +
    solar_pct / 100 * 0.10 +
    green_roofs_pct / 100 * 0.02
)

st.divider()
st.subheader("Projected Outcomes")

c1, c2, c3, c4 = st.columns(4)
with c1:
    st.metric("CO₂ Reduction", f"{total_co2_saved:,.0f} t/yr",
              delta=f"−{co2_pct:.1f}% of city total", delta_color="off")
with c2:
    st.metric("Water Saved", f"{water_saved:.0f} ML/yr")
with c3:
    st.metric("Waste Diverted from Landfill", f"{waste_diverted:,.0f} t/yr")
with c4:
    st.metric("Annual Energy Savings", f"£{energy_saved / 1_000_000:.1f}M/yr")

''

breakdown = pd.DataFrame({
    "Policy": ["Public transport shift", "EV adoption", "Building insulation",
               "Local food sourcing", "Solar panels", "Tree planting"],
    "CO₂ Saved (t/yr)": [
        round(saved_transport), round(saved_ev), round(saved_insulation),
        round(max(0, saved_local_food)), round(max(0, saved_solar)), round(saved_trees),
    ]
}).sort_values("CO₂ Saved (t/yr)", ascending=False)

st.bar_chart(breakdown.set_index("Policy"))

if co2_pct > 40:
    st.success(f"This combination achieves a **{co2_pct:.0f}% CO₂ reduction** — a credible pathway to carbon neutrality.")
elif co2_pct > 15:
    st.info(f"This combination achieves a **{co2_pct:.0f}% CO₂ reduction**. A good start — layer in more measures to go further.")
elif co2_pct > 0:
    st.warning(f"Current policies would reduce CO₂ by only **{co2_pct:.1f}%**. Bolder action is needed to meet climate targets.")
else:
    st.info("Adjust the sliders above to model different policy combinations and see their projected impact.")
