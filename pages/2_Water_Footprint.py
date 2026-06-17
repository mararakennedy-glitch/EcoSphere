import streamlit as st
import pandas as pd

st.set_page_config(page_title="Water Footprint Navigator", page_icon="💧", layout="wide")

'''
# 💧 Water Footprint Navigator
Track how your daily activities affect the city's water resources.
'''

st.divider()
st.subheader("Your Household")

col1, col2 = st.columns(2)

with col1:
    people = st.number_input("People in household", min_value=1, max_value=20, value=3)
    shower_mins = st.slider("Average shower length (minutes)", 1, 30, 8)
    showers_pd = st.slider("Showers per person per day", 0, 3, 1)
    laundry = st.slider("Laundry loads per week", 0, 20, 4)
    dishwasher = st.slider("Dishwasher uses per week (0 = hand wash)", 0, 21, 5)

with col2:
    flushes = st.slider("Toilet flushes per person per day", 2, 10, 5)
    garden = st.checkbox("Do you water a garden?")
    garden_mins = st.slider("Garden watering (minutes/week)", 0, 300, 30) if garden else 0
    car_washes = st.slider("Car washes per month", 0, 10, 1)

# Calculations
SHOWER_LPM = 9
LAUNDRY_L = 50
DISHWASHER_L = 14
HAND_WASH_L = 28
TOILET_L = 6
GARDEN_LPM = 15
CAR_WASH_L = 150
DRINK_LPD = 5

d_shower = shower_mins * SHOWER_LPM * showers_pd * people
d_laundry = (laundry * LAUNDRY_L) / 7
d_dishwasher = (dishwasher * DISHWASHER_L) / 7 if dishwasher > 0 else HAND_WASH_L * 7 / 7
d_toilet = flushes * TOILET_L * people
d_garden = (garden_mins * GARDEN_LPM) / 7
d_car = (car_washes * CAR_WASH_L) / 30
d_drink = DRINK_LPD * people

total = d_shower + d_laundry + d_dishwasher + d_toilet + d_garden + d_car + d_drink
per_person = total / people
CITY_AVG = 150

st.divider()
st.subheader("Your Water Footprint")

c1, c2, c3 = st.columns(3)
with c1:
    st.metric("Daily Household Use", f"{total:,.0f} L")
with c2:
    st.metric("Per Person Per Day", f"{per_person:,.0f} L",
              delta=f"{per_person - CITY_AVG:+.0f} L vs city average",
              delta_color="inverse")
with c3:
    st.metric("Weekly Household Total", f"{total * 7:,.0f} L",
              help=f"Equivalent to {total * 7 / 150:.0f} bathtubs")

''

breakdown = pd.DataFrame({
    "Activity": ["Showers", "Laundry", "Dishwashing", "Toilet", "Garden", "Car Washing", "Drinking & Cooking"],
    "Litres / day": [round(d_shower), round(d_laundry), round(d_dishwasher),
                     round(d_toilet), round(d_garden), round(d_car), round(d_drink)]
}).sort_values("Litres / day", ascending=False)

st.bar_chart(breakdown.set_index("Activity"))

st.divider()

if per_person > CITY_AVG * 1.2:
    st.warning(
        f"Your per-person use ({per_person:.0f} L/day) is **{((per_person / CITY_AVG) - 1) * 100:.0f}% above** "
        f"the city average of {CITY_AVG} L/day. Shorter showers and fixing leaks can make a big difference."
    )
elif per_person < CITY_AVG * 0.8:
    st.success(
        f"Excellent! Your per-person use ({per_person:.0f} L/day) is **{(1 - (per_person / CITY_AVG)) * 100:.0f}% below** "
        f"the city average. You're a water champion!"
    )
else:
    st.info(f"Your per-person use ({per_person:.0f} L/day) is close to the city average of {CITY_AVG} L/day.")

st.info(
    f"**Hidden water fact:** Your weekly laundry and shower habits alone use **{(d_shower + d_laundry) * 7:,.0f} litres** — "
    f"enough to fill **{(d_shower + d_laundry) * 7 / 150:.0f} bathtubs**."
)
