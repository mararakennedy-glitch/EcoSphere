import streamlit as st

st.set_page_config(
    page_title="EcoSphere City",
    page_icon="🌍",
    layout="wide",
)

'''
# 🌍 EcoSphere City
### *Understand the hidden ecosystem behind city life.*

Cities consume water, generate waste, alter temperatures, affect air movement, and depend on
ecosystem services that most people never notice. EcoSphere City helps residents, businesses,
and city planners understand these connections and make smarter decisions.
'''

st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("Core Modules")
    st.info("💧 **Water Footprint Navigator**\n\nEstimate your household water use, compare yourself to the city average, and discover where your hidden water goes.")
    ''
    st.info("♻️ **Circular City Hub**\n\nMap resource flows across the city. Find circular economy opportunities — food waste to compost, greywater to irrigation, recyclables to local processors.")
    ''
    st.info("🌡️ **Climate Adaptation Planner**\n\nExplore future climate scenarios (rainfall, temperature, population) and get tailored adaptation strategies.")

with col2:
    st.subheader("Decision Tools")
    st.info("🛒 **Sustainable Choices Engine**\n\nCompare the environmental impact of transport, food, and product choices. Practical alternatives — no guilt.")
    ''
    st.info("💰 **Ecosystem Economy Dashboard**\n\nSee the economic value of nature in your city: the £millions saved every year by trees, wetlands, and green spaces.")
    ''
    st.info("🔗 **Urban Symbiosis Network**\n\nConnect city systems for mutual benefit. One business's waste is another's resource. Find your partnership.")

with col3:
    st.subheader("Advanced Features")
    st.success("⭐ **EcoScore**\n\nEvery neighbourhood receives a sustainability score across five dimensions: water, waste, climate, behaviour, and ecosystem.")
    ''
    st.success("🏙️ **City Simulation Engine**\n\nTest city policies before committing. What if 30% of residents switched to public transport? What if every building harvested rainwater?")
    ''
    st.success("🏆 **Community Challenges**\n\nNeighbourhoods compete to improve their EcoScores through real community actions this month.")
    ''
    st.success("🌱 **School Green Score Tracker**\n\nStudents log daily eco-actions to earn points, build streaks, and climb a leaderboard by house and class.")

st.divider()

st.markdown("""
### Why EcoSphere City?

Most ecosystem apps ask users to identify plants or animals.

**EcoSphere City asks a much bigger question:**

> *How healthy is the relationship between a city and the ecosystem that supports it?*

Use the sidebar to explore any module.
""")
