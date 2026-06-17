import streamlit as st
import pandas as pd

st.set_page_config(page_title="Sustainable Choices Engine", page_icon="🛒", layout="wide")

'''
# 🛒 Sustainable Choices Engine
Compare the environmental impact of everyday choices.
Instead of guilt-tripping, we focus on practical alternatives.
'''

st.divider()

category = st.radio("Choose a category", ["🚗 Transport", "🍽️ Food", "🛍️ Products"], horizontal=True)

st.divider()

# ---- Transport ---------------------------------------------------------------
if category == "🚗 Transport":
    st.subheader("Transport Comparison")

    transport_df = pd.DataFrame({
        "Mode": ["Car (petrol)", "Car (diesel)", "Electric car", "Bus", "Train / Metro",
                 "E-bike", "Cycling", "Walking"],
        "CO₂ (g/km)": [170, 150, 70, 82, 41, 8, 0, 0],
        "Cost (p/km)": [25, 23, 12, 15, 10, 3, 2, 0],
        "Calories burned/km": [0, 0, 0, 0, 0, 15, 40, 60],
    })

    c1, c2 = st.columns(2)
    with c1:
        opt_a = st.selectbox("Compare:", transport_df["Mode"].tolist(), index=0)
    with c2:
        opt_b = st.selectbox("with:", transport_df["Mode"].tolist(), index=4)
    distance = st.slider("Distance (km)", 1, 100, 10)

    a = transport_df[transport_df["Mode"] == opt_a].iloc[0]
    b = transport_df[transport_df["Mode"] == opt_b].iloc[0]
    co2_diff = (a["CO₂ (g/km)"] - b["CO₂ (g/km)"]) * distance
    cost_diff = (a["Cost (p/km)"] - b["Cost (p/km)"]) * distance / 100
    annual_co2 = co2_diff / 1000 * 220

    c1, c2, c3 = st.columns(3)
    with c1:
        st.metric(f"CO₂: {opt_a}", f"{a['CO₂ (g/km)'] * distance / 1000:.3f} kg")
        st.metric(f"CO₂: {opt_b}", f"{b['CO₂ (g/km)'] * distance / 1000:.3f} kg")
    with c2:
        st.metric("CO₂ saved by switching", f"{co2_diff / 1000:.2f} kg",
                  delta_color="normal" if co2_diff > 0 else "inverse")
        st.metric("Cost saved by switching", f"£{cost_diff:.2f}",
                  delta_color="normal" if cost_diff > 0 else "inverse")
    with c3:
        st.metric("Annual CO₂ saved (daily commute)", f"{annual_co2:.0f} kg",
                  help="Based on 220 working days per year")
        trees = annual_co2 / 21
        st.metric("Equivalent trees planted", f"{max(0, trees):.0f}")

    ''
    st.bar_chart(transport_df.set_index("Mode")["CO₂ (g/km)"])

# ---- Food --------------------------------------------------------------------
elif category == "🍽️ Food":
    st.subheader("Food Carbon & Water Footprint")

    food_df = pd.DataFrame({
        "Food": ["Beef", "Lamb", "Pork", "Chicken", "Fish (farmed)", "Eggs",
                 "Dairy (milk/litre)", "Vegetables (imported)", "Vegetables (local)",
                 "Pulses / Lentils", "Tofu"],
        "CO₂ (kg/kg)": [27.0, 39.2, 12.1, 6.9, 6.1, 4.5, 3.2, 4.0, 2.0, 0.9, 3.0],
        "Water (L/kg)": [15400, 10400, 5900, 4300, 2000, 3300, 1020, 300, 200, 900, 700],
    })

    c1, c2 = st.columns(2)
    with c1:
        food_a = st.selectbox("Compare:", food_df["Food"].tolist(), index=0)
    with c2:
        food_b = st.selectbox("with:", food_df["Food"].tolist(), index=8)
    qty = st.slider("Quantity (kg per week)", 0.1, 5.0, 0.5, 0.1)

    a = food_df[food_df["Food"] == food_a].iloc[0]
    b = food_df[food_df["Food"] == food_b].iloc[0]

    c1, c2 = st.columns(2)
    with c1:
        st.metric(f"CO₂: {food_a}", f"{a['CO₂ (kg/kg)'] * qty:.2f} kg/week")
        st.metric(f"Water: {food_a}", f"{a['Water (L/kg)'] * qty:,.0f} L/week")
    with c2:
        st.metric(f"CO₂: {food_b}", f"{b['CO₂ (kg/kg)'] * qty:.2f} kg/week")
        st.metric(f"Water: {food_b}", f"{b['Water (L/kg)'] * qty:,.0f} L/week")

    annual_co2 = (a["CO₂ (kg/kg)"] - b["CO₂ (kg/kg)"]) * qty * 52
    annual_water = (a["Water (L/kg)"] - b["Water (L/kg)"]) * qty * 52
    if annual_co2 > 0:
        st.success(
            f"Switching from **{food_a}** to **{food_b}** would save **{annual_co2:.0f} kg CO₂** "
            f"and **{annual_water:,.0f} litres of water** per year."
        )
    ''
    st.bar_chart(food_df.set_index("Food")["CO₂ (kg/kg)"])

# ---- Products ----------------------------------------------------------------
else:
    st.subheader("Product Lifecycle Impact")

    prod_df = pd.DataFrame({
        "Product": ["Single-use plastic bottle", "Reusable bottle (per use)",
                    "Plastic bag (single use)", "Cotton tote bag (per use after 50 uses)",
                    "Fast fashion item", "Second-hand clothing item",
                    "Paper coffee cup", "Reusable coffee cup (per use after 100 uses)"],
        "CO₂ per use (g)": [83, 7, 33, 22, 8000, 200, 60, 9],
        "Water per use (L)": [3.0, 0.1, 1.8, 0.5, 2700, 50, 2.0, 0.5],
    })

    c1, c2 = st.columns(2)
    with c1:
        prod_a = st.selectbox("Compare:", prod_df["Product"].tolist(), index=0)
    with c2:
        prod_b = st.selectbox("with:", prod_df["Product"].tolist(), index=1)
    uses = st.slider("Uses per year", 1, 500, 100)

    a = prod_df[prod_df["Product"] == prod_a].iloc[0]
    b = prod_df[prod_df["Product"] == prod_b].iloc[0]

    c1, c2 = st.columns(2)
    with c1:
        st.metric(f"Annual CO₂: {prod_a[:25]}…", f"{a['CO₂ per use (g)'] * uses / 1000:.2f} kg")
        st.metric(f"Annual water: {prod_a[:25]}…", f"{a['Water per use (L)'] * uses:,.0f} L")
    with c2:
        st.metric(f"Annual CO₂: {prod_b[:25]}…", f"{b['CO₂ per use (g)'] * uses / 1000:.2f} kg")
        st.metric(f"Annual water: {prod_b[:25]}…", f"{b['Water per use (L)'] * uses:,.0f} L")

    co2_saved = (a["CO₂ per use (g)"] - b["CO₂ per use (g)"]) * uses / 1000
    if co2_saved > 0:
        st.success(
            f"Switching saves **{co2_saved:.2f} kg CO₂** per year — "
            f"equivalent to driving **{co2_saved / 0.17:.0f} km** less by car."
        )
    ''
    st.bar_chart(prod_df.set_index("Product")["CO₂ per use (g)"])
