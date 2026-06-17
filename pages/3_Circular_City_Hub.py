import streamlit as st
import pandas as pd

st.set_page_config(page_title="Circular City Hub", page_icon="♻️", layout="wide")

'''
# ♻️ Circular City Hub
Map resource flows throughout the city and identify circular economy opportunities.
The goal: reduce waste and create a circular economy where one system's output feeds another's input.
'''

st.divider()

st.subheader("Where Does Your City's Waste Go — and Where Could It?")

flows = [
    ("🍽️ Restaurant & household food waste", "Landfill / incineration", "Community composting hubs"),
    ("🌱 Compost", "Unused / exported", "Urban gardens & allotments"),
    ("🥬 Urban garden produce", "Replaces imported food", "Reduced food transport emissions"),
    ("🚿 Greywater (sinks, showers)", "Sewer treatment plant", "Garden & toilet irrigation"),
    ("📦 Cardboard & packaging", "Mixed waste / overseas export", "Local reprocessing businesses"),
    ("🌡️ Building heat waste", "Atmosphere", "District heating for nearby homes"),
    ("🍺 Brewery spent grain", "Animal feed import", "Local bakeries / urban farms"),
]

for icon_waste, current, opportunity in flows:
    c1, c2, c3 = st.columns([3, 3, 4])
    with c1:
        st.error(f"**{icon_waste}**\n\n→ Currently: {current}")
    with c3:
        st.success(f"✅ Could go to: **{opportunity}**")
    st.write("")

st.divider()

st.subheader("🔄 The Food Waste Symbiosis Chain")
st.caption("Follow one piece of food waste through the city's circular economy")

steps = [
    ("🍽️", "Restaurant & household food waste", "Collected nightly — an untapped resource"),
    ("🏭", "Community composting hub", "Transforms waste into rich soil in 6–8 weeks"),
    ("🌱", "Urban allotments & gardens", "Compost improves soil → fresh local produce"),
    ("🏪", "Neighbourhood food market", "Fresh local produce, shorter supply chains"),
    ("🚛", "Fewer delivery lorries needed", "Less transport, less packaging, less fuel"),
    ("🌍", "Lower city carbon emissions", "Measurable reduction in transport CO₂"),
]

for i, (icon, title, desc) in enumerate(steps):
    ca, cb = st.columns([1, 9])
    with ca:
        st.markdown(f"### {icon}")
    with cb:
        st.markdown(f"**{title}**  \n{desc}")
    if i < len(steps) - 1:
        st.markdown("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;⬇️")

st.divider()

st.subheader("Opportunity Finder")
st.caption("How circular is your city today? Adjust the sliders to see the improvement potential.")

c1, c2 = st.columns(2)

with c1:
    food_pct = st.slider("% of food waste currently composted", 0, 100, 15)
    grey_pct = st.slider("% of greywater currently reused", 0, 100, 5)
    recycle_pct = st.slider("Current recycling rate (%)", 0, 100, 42)

with c2:
    st.metric("Food composting gap", f"{100 - food_pct}% untapped")
    st.metric("Greywater reuse gap", f"{100 - grey_pct}% untapped")
    st.metric("Recycling improvement potential", f"{100 - recycle_pct}% untapped")

impact = pd.DataFrame({
    "Resource Flow": ["Food waste → Compost", "Greywater → Irrigation", "Recyclables → Local Processing"],
    "Current (%)": [food_pct, grey_pct, recycle_pct],
    "Gap (%)": [100 - food_pct, 100 - grey_pct, 100 - recycle_pct],
    "CO₂ saved if gap closed (tonnes/yr)": [
        round((100 - food_pct) * 150),
        round((100 - grey_pct) * 80),
        round((100 - recycle_pct) * 120),
    ]
})

st.dataframe(impact, use_container_width=True, hide_index=True)
