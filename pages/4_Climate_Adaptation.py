import streamlit as st
import pandas as pd

st.set_page_config(page_title="Climate Adaptation Planner", page_icon="🌡️", layout="wide")

'''
# 🌡️ Climate Adaptation Planner
Explore future climate scenarios and discover adaptation strategies tailored to your city.
'''

st.divider()
st.subheader("Set Your Scenario")
st.caption("Adjust the sliders to model different climate futures and see the projected impacts.")

col1, col2 = st.columns(2)

with col1:
    rainfall = st.slider("Change in annual rainfall (%)", -50, 50, -10, format="%+d%%",
                         help="Negative = drier future, Positive = wetter future")
    temp = st.slider("Temperature rise (°C above current)", 0.0, 5.0, 1.5, 0.5)
    pop = st.slider("Population change (%)", -20, 100, 15, format="%+d%%")

with col2:
    extreme = st.slider("Increase in extreme weather events (%)", 0, 200, 40, format="%+d%%")
    sea_level = st.slider("Sea level rise (cm)", 0, 100, 20)
    green_cover = st.slider("Urban green cover (%)", 5, 60, 20,
                            help="Current % of city area covered by parks, gardens, trees")

st.divider()
st.subheader("Projected Impacts")

water_avail = max(-80, round(rainfall * 1.1 - temp * 8 + green_cover * 0.3))
flood_risk  = min(100, max(0, round(-rainfall * 0.4 + extreme * 0.4 + sea_level * 0.5 - green_cover * 0.9)))
heat_stress = min(100, max(0, round(temp * 17 + pop * 0.08 - green_cover * 1.2)))
food_sec    = max(-60, round(rainfall * 0.7 - temp * 6 + green_cover * 0.5 - pop * 0.12))
energy_dem  = round(temp * 5 + pop * 0.3)
biodiversity = max(-80, round(rainfall * 0.4 - temp * 12 + green_cover * 2.0 - extreme * 0.2))

c1, c2, c3 = st.columns(3)
with c1:
    st.metric("Water Availability", f"{water_avail:+d}%",
              delta_color="normal" if water_avail >= 0 else "inverse")
    st.metric("Flood Risk", f"{flood_risk:+d}%", delta_color="inverse")
with c2:
    st.metric("Heat Stress Index", f"{heat_stress:+d}%", delta_color="inverse")
    st.metric("Food Security", f"{food_sec:+d}%",
              delta_color="normal" if food_sec >= 0 else "inverse")
with c3:
    st.metric("Energy Demand", f"{energy_dem:+d}%", delta_color="inverse")
    st.metric("Biodiversity", f"{biodiversity:+d}%",
              delta_color="normal" if biodiversity >= 0 else "inverse")

st.divider()
st.subheader("Recommended Adaptation Strategies")

strategies = []
if water_avail < -10:
    strategies.append(("💧 Water Security",
                        "Invest in water recycling, mandatory rainwater harvesting on new buildings, and drought-resistant urban landscaping."))
if flood_risk > 30:
    strategies.append(("🌊 Flood Resilience",
                        "Expand wetland buffer zones, implement sustainable urban drainage systems (SUDS), and restrict building in flood plains."))
if heat_stress > 20:
    strategies.append(("🌳 Urban Cooling",
                        "Plant shade trees along streets, create green corridors, and install green roofs and living walls on commercial buildings."))
if food_sec < -10:
    strategies.append(("🥬 Food Resilience",
                        "Expand urban growing spaces, support community gardens, and develop local food networks to cut supply chain vulnerability."))
if energy_dem > 10:
    strategies.append(("⚡ Energy Efficiency",
                        "Retrofit buildings with insulation, expand renewable energy generation, and implement district heating and cooling networks."))
if biodiversity < -15:
    strategies.append(("🦋 Biodiversity Corridors",
                        "Connect fragmented green spaces to allow wildlife movement, restore native planting, and reduce light pollution in key areas."))

if strategies:
    for title, desc in strategies:
        st.info(f"**{title}**\n\n{desc}")
else:
    st.success("Your scenario shows relatively resilient conditions. Continue maintaining and expanding green infrastructure to keep it that way.")
