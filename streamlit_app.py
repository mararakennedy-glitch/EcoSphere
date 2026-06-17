import streamlit as st
import pandas as pd
from pathlib import Path
from datetime import date, timedelta

st.set_page_config(
    page_title="EcoSphere City",
    page_icon="🌍",
    layout="wide",
)

DATA_DIR = Path(__file__).parent / "data"

# ============================================================
# DATA LOADERS
# ============================================================

@st.cache_data
def load_students():
    return pd.read_csv(DATA_DIR / "students.csv")

@st.cache_data
def load_action_types():
    return pd.read_csv(DATA_DIR / "action_types.csv")

@st.cache_data
def load_actions_log():
    df = pd.read_csv(DATA_DIR / "actions_log.csv")
    df["date"] = pd.to_datetime(df["date"]).dt.date
    return df

@st.cache_data
def load_neighbourhoods():
    df = pd.read_csv(DATA_DIR / "neighbourhoods.csv")
    dims = ["water_efficiency", "waste_circularity", "climate_resilience",
            "sustainable_behaviour", "ecosystem_contributions"]
    df["ecoscore"] = df[dims].mean(axis=1).round(1)
    return df

@st.cache_data
def load_ecosystem_values():
    return pd.read_csv(DATA_DIR / "ecosystem_values.csv")

# ============================================================
# SCHOOL TRACKER HELPERS
# ============================================================

def compute_streak(student_id: int, log_df: pd.DataFrame) -> int:
    student_dates = log_df[log_df["student_id"] == student_id]["date"].unique()
    if len(student_dates) == 0:
        return 0
    sorted_dates = sorted(student_dates, reverse=True)
    today = date.today()
    yesterday = today - timedelta(days=1)
    if sorted_dates[0] not in (today, yesterday):
        return 0
    streak = 1
    current = sorted_dates[0]
    for d in sorted_dates[1:]:
        if d == current - timedelta(days=1):
            streak += 1
            current = d
        else:
            break
    return streak


def append_action(student_id: int, action_id: int, points: int) -> None:
    log_path = DATA_DIR / "actions_log.csv"
    existing = pd.read_csv(log_path)
    new_log_id = int(existing["log_id"].max()) + 1
    new_row = pd.DataFrame([{
        "log_id": new_log_id,
        "student_id": student_id,
        "date": date.today().isoformat(),
        "action_id": action_id,
        "points": points,
    }])
    pd.concat([existing, new_row], ignore_index=True).to_csv(log_path, index=False)
    st.cache_data.clear()


def get_individual_leaderboard(log_df, students_df):
    totals = log_df.groupby("student_id")["points"].sum().reset_index()
    merged = totals.merge(students_df, on="student_id")
    return (
        merged.sort_values("points", ascending=False)
        .reset_index(drop=True)
        [["name", "house", "class", "points"]]
    )


def get_house_leaderboard(log_df, students_df):
    merged = log_df.merge(students_df, on="student_id")
    return (
        merged.groupby("house")["points"]
        .sum()
        .sort_values(ascending=False)
        .reset_index()
        .rename(columns={"points": "total_points"})
    )


def get_class_leaderboard(log_df, students_df):
    merged = log_df.merge(students_df, on="student_id")
    return (
        merged.groupby("class")["points"]
        .sum()
        .sort_values(ascending=False)
        .reset_index()
        .rename(columns={"points": "total_points"})
    )


def get_weekly_history(student_id: int, log_df: pd.DataFrame) -> pd.DataFrame:
    cutoff = date.today() - timedelta(days=6)
    student_log = log_df[
        (log_df["student_id"] == student_id) & (log_df["date"] >= cutoff)
    ]
    daily = student_log.groupby("date")["points"].sum().reset_index()
    all_days = pd.DataFrame({"date": [cutoff + timedelta(days=i) for i in range(7)]})
    return all_days.merge(daily, on="date", how="left").fillna(0).astype({"points": int})

# ============================================================
# SIDEBAR NAVIGATION
# ============================================================

st.sidebar.title("🌍 EcoSphere City")
st.sidebar.caption("Understand the hidden ecosystem behind city life.")
st.sidebar.divider()

page = st.sidebar.radio("Navigate to", [
    "🌍 Home",
    "🌱 School Green Score Tracker",
    "💧 Water Footprint Navigator",
    "♻️ Circular City Hub",
    "🌡️ Climate Adaptation Planner",
    "🛒 Sustainable Choices Engine",
    "💰 Ecosystem Economy Dashboard",
    "🔗 Urban Symbiosis Network",
    "⭐ EcoScore",
    "🏙️ City Simulation Engine",
    "🏆 Community Challenges",
])

# ============================================================
# HOME
# ============================================================

if page == "🌍 Home":
    st.title("🌍 EcoSphere City")
    st.subheader("*Understand the hidden ecosystem behind city life.*")
    st.markdown(
        "Cities consume water, generate waste, alter temperatures, affect air movement, and depend on "
        "ecosystem services that most people never notice. **EcoSphere City** helps residents, businesses, "
        "and city planners understand these connections and make smarter decisions."
    )
    st.divider()

    col1, col2, col3 = st.columns(3)
    with col1:
        st.subheader("Core Modules")
        st.info("💧 **Water Footprint Navigator**\n\nEstimate your household water use, compare yourself to the city average, and discover where your hidden water goes.")
        st.info("♻️ **Circular City Hub**\n\nMap resource flows across the city. Find circular economy opportunities — food waste to compost, greywater to irrigation, recyclables to local processors.")
        st.info("🌡️ **Climate Adaptation Planner**\n\nExplore future climate scenarios (rainfall, temperature, population) and get tailored adaptation strategies.")

    with col2:
        st.subheader("Decision Tools")
        st.info("🛒 **Sustainable Choices Engine**\n\nCompare the environmental impact of transport, food, and product choices. Practical alternatives — no guilt.")
        st.info("💰 **Ecosystem Economy Dashboard**\n\nSee the economic value of nature in your city: the £millions saved every year by trees, wetlands, and green spaces.")
        st.info("🔗 **Urban Symbiosis Network**\n\nConnect city systems for mutual benefit. One business's waste is another's resource. Find your partnership.")

    with col3:
        st.subheader("Advanced Features")
        st.success("⭐ **EcoScore**\n\nEvery neighbourhood receives a sustainability score across five dimensions: water, waste, climate, behaviour, and ecosystem.")
        st.success("🏙️ **City Simulation Engine**\n\nTest city policies before committing. What if 30% of residents switched to public transport?")
        st.success("🏆 **Community Challenges**\n\nNeighbourhoods compete to improve their EcoScores through real community actions this month.")
        st.success("🌱 **School Green Score Tracker**\n\nStudents log daily eco-actions to earn points, build streaks, and climb a leaderboard by house and class.")

    st.divider()
    st.markdown("""
### Why EcoSphere City?

Most ecosystem apps ask users to identify plants or animals.

**EcoSphere City asks a much bigger question:**

> *How healthy is the relationship between a city and the ecosystem that supports it?*

Use the sidebar to explore any module.
""")

# ============================================================
# SCHOOL GREEN SCORE TRACKER
# ============================================================

elif page == "🌱 School Green Score Tracker":
    st.title("🌱 School Green Score Tracker")
    st.markdown("Track your eco-actions, earn points, and help your house climb the leaderboard!")
    st.divider()

    students_df = load_students()
    action_types_df = load_action_types()
    log_df = load_actions_log()

    tab_log, tab_board, tab_stats = st.tabs(["🌱 Log an Action", "🏆 Leaderboard", "📊 My Stats"])

    with tab_log:
        st.header("Log Today's Eco-Action", divider="green")

        selected_name = st.selectbox("Your name", students_df["name"].tolist())
        selected_student = students_df[students_df["name"] == selected_name].iloc[0]

        def action_label(action_name):
            pts = action_types_df.loc[action_types_df["action_name"] == action_name, "points"].values[0]
            return f"{action_name}  (+{pts} pts)"

        selected_action_name = st.selectbox(
            "What eco-action did you take today?",
            action_types_df["action_name"].tolist(),
            format_func=action_label,
        )
        selected_action = action_types_df[action_types_df["action_name"] == selected_action_name].iloc[0]
        st.caption(selected_action["description"])

        with st.form("log_form", clear_on_submit=True):
            submitted = st.form_submit_button(f"Submit — earn {selected_action['points']} pts 🌱")

        if submitted:
            append_action(
                student_id=int(selected_student["student_id"]),
                action_id=int(selected_action["action_id"]),
                points=int(selected_action["points"]),
            )
            log_df = load_actions_log()
            streak = compute_streak(int(selected_student["student_id"]), log_df)
            st.success(f"Nice one, {selected_student['name'].split()[0]}! Action logged.")
            c1, c2 = st.columns(2)
            with c1:
                st.metric("Points Earned", selected_action["points"])
            with c2:
                st.metric("Current Streak", f"{streak} day{'s' if streak != 1 else ''} 🔥")

    with tab_board:
        st.header("Leaderboard", divider="green")
        view = st.radio("View by", ["Individual", "House", "Class"], horizontal=True)

        if view == "Individual":
            lb_df = get_individual_leaderboard(log_df, students_df)
            st.bar_chart(lb_df.set_index("name")["points"])
            st.dataframe(
                lb_df.rename(columns={"name": "Student", "house": "House", "class": "Class", "points": "Total Points"}),
                use_container_width=True,
            )
        elif view == "House":
            lb_df = get_house_leaderboard(log_df, students_df)
            st.bar_chart(lb_df.set_index("house")["total_points"])
            st.dataframe(
                lb_df.rename(columns={"house": "House", "total_points": "Total Points"}),
                use_container_width=True, hide_index=True,
            )
        else:
            lb_df = get_class_leaderboard(log_df, students_df)
            st.bar_chart(lb_df.set_index("class")["total_points"])
            st.dataframe(
                lb_df.rename(columns={"class": "Class", "total_points": "Total Points"}),
                use_container_width=True, hide_index=True,
            )

    with tab_stats:
        st.header("My Stats", divider="green")
        stat_name = st.selectbox("Select student", students_df["name"].tolist(), key="stats_sel")
        stat_student = students_df[students_df["name"] == stat_name].iloc[0]
        sid = int(stat_student["student_id"])
        student_log = log_df[log_df["student_id"] == sid]
        total_points = int(student_log["points"].sum())
        total_actions = len(student_log)
        streak = compute_streak(sid, log_df)

        c1, c2, c3 = st.columns(3)
        with c1:
            st.metric("Total Points", total_points)
        with c2:
            st.metric("Actions Logged", total_actions)
        with c3:
            st.metric("Current Streak", f"{streak} day{'s' if streak != 1 else ''} 🔥")

        st.subheader("Points This Week")
        weekly_df = get_weekly_history(sid, log_df)
        st.bar_chart(weekly_df.set_index("date")["points"])

        st.subheader("Recent Actions")
        recent = (
            student_log
            .merge(action_types_df[["action_id", "action_name"]], on="action_id")
            .sort_values("date", ascending=False)
            .head(10)
            [["date", "action_name", "points"]]
            .rename(columns={"date": "Date", "action_name": "Action", "points": "Points"})
        )
        st.dataframe(recent, use_container_width=True, hide_index=True)

# ============================================================
# WATER FOOTPRINT NAVIGATOR
# ============================================================

elif page == "💧 Water Footprint Navigator":
    st.title("💧 Water Footprint Navigator")
    st.markdown("Track how your daily activities affect the city's water resources.")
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

    SHOWER_LPM = 9
    LAUNDRY_L = 50
    DISHWASHER_L = 14
    HAND_WASH_L = 28
    TOILET_L = 6
    GARDEN_LPM = 15
    CAR_WASH_L = 150
    DRINK_LPD = 5

    d_shower    = shower_mins * SHOWER_LPM * showers_pd * people
    d_laundry   = (laundry * LAUNDRY_L) / 7
    d_dishwasher= (dishwasher * DISHWASHER_L) / 7 if dishwasher > 0 else float(HAND_WASH_L)
    d_toilet    = flushes * TOILET_L * people
    d_garden    = (garden_mins * GARDEN_LPM) / 7
    d_car       = (car_washes * CAR_WASH_L) / 30
    d_drink     = DRINK_LPD * people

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
        f"**Hidden water fact:** Your weekly laundry and shower habits alone use "
        f"**{(d_shower + d_laundry) * 7:,.0f} litres** — "
        f"enough to fill **{(d_shower + d_laundry) * 7 / 150:.0f} bathtubs**."
    )

# ============================================================
# CIRCULAR CITY HUB
# ============================================================

elif page == "♻️ Circular City Hub":
    st.title("♻️ Circular City Hub")
    st.markdown(
        "Map resource flows throughout the city and identify circular economy opportunities. "
        "The goal: reduce waste and create a circular economy where one system's output feeds another's input."
    )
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

    for waste, current, opportunity in flows:
        c1, c2, c3 = st.columns([3, 3, 4])
        with c1:
            st.error(f"**{waste}**\n\n→ Currently: {current}")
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
        food_pct    = st.slider("% of food waste currently composted", 0, 100, 15)
        grey_pct    = st.slider("% of greywater currently reused", 0, 100, 5)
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

# ============================================================
# CLIMATE ADAPTATION PLANNER
# ============================================================

elif page == "🌡️ Climate Adaptation Planner":
    st.title("🌡️ Climate Adaptation Planner")
    st.markdown("Explore future climate scenarios and discover adaptation strategies tailored to your city.")
    st.divider()

    st.subheader("Set Your Scenario")
    st.caption("Adjust the sliders to model different climate futures and see the projected impacts.")

    col1, col2 = st.columns(2)
    with col1:
        rainfall    = st.slider("Change in annual rainfall (%)", -50, 50, -10, format="%+d%%",
                                help="Negative = drier future, Positive = wetter future")
        temp        = st.slider("Temperature rise (°C above current)", 0.0, 5.0, 1.5, 0.5)
        pop         = st.slider("Population change (%)", -20, 100, 15, format="%+d%%")
    with col2:
        extreme     = st.slider("Increase in extreme weather events (%)", 0, 200, 40, format="%+d%%")
        sea_level   = st.slider("Sea level rise (cm)", 0, 100, 20)
        green_cover = st.slider("Urban green cover (%)", 5, 60, 20,
                                help="Current % of city area covered by parks, gardens, trees")

    st.divider()
    st.subheader("Projected Impacts")

    water_avail  = max(-80, round(rainfall * 1.1 - temp * 8 + green_cover * 0.3))
    flood_risk   = min(100, max(0, round(-rainfall * 0.4 + extreme * 0.4 + sea_level * 0.5 - green_cover * 0.9)))
    heat_stress  = min(100, max(0, round(temp * 17 + pop * 0.08 - green_cover * 1.2)))
    food_sec     = max(-60, round(rainfall * 0.7 - temp * 6 + green_cover * 0.5 - pop * 0.12))
    energy_dem   = round(temp * 5 + pop * 0.3)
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

# ============================================================
# SUSTAINABLE CHOICES ENGINE
# ============================================================

elif page == "🛒 Sustainable Choices Engine":
    st.title("🛒 Sustainable Choices Engine")
    st.markdown("Compare the environmental impact of everyday choices. Practical alternatives — no guilt.")
    st.divider()

    category = st.radio("Choose a category", ["🚗 Transport", "🍽️ Food", "🛍️ Products"], horizontal=True)
    st.divider()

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
        co2_diff  = (a["CO₂ (g/km)"] - b["CO₂ (g/km)"]) * distance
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
            st.metric("Equivalent trees planted", f"{max(0, annual_co2 / 21):.0f}")

        st.bar_chart(transport_df.set_index("Mode")["CO₂ (g/km)"])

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

        annual_co2   = (a["CO₂ (kg/kg)"] - b["CO₂ (kg/kg)"]) * qty * 52
        annual_water = (a["Water (L/kg)"] - b["Water (L/kg)"]) * qty * 52
        if annual_co2 > 0:
            st.success(
                f"Switching from **{food_a}** to **{food_b}** would save **{annual_co2:.0f} kg CO₂** "
                f"and **{annual_water:,.0f} litres of water** per year."
            )
        st.bar_chart(food_df.set_index("Food")["CO₂ (kg/kg)"])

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
        st.bar_chart(prod_df.set_index("Product")["CO₂ per use (g)"])

# ============================================================
# ECOSYSTEM ECONOMY DASHBOARD
# ============================================================

elif page == "💰 Ecosystem Economy Dashboard":
    st.title("💰 Ecosystem Economy Dashboard")
    st.markdown(
        "This is what makes EcoSphere City unique. "
        "Discover the hidden economic value of nature — the millions of pounds saved every year "
        "by trees, wetlands, green spaces, and urban vegetation."
    )
    st.divider()

    df = load_ecosystem_values()
    total = df["annual_value_million"].sum()

    st.subheader("Annual Economic Value of Ecosystem Services — Greenfield City")
    st.caption("Estimated annual contribution of nature to city wellbeing and the local economy.")

    c1, c2 = st.columns([2, 1])
    with c1:
        st.bar_chart(df.set_index("service")["annual_value_million"])
    with c2:
        st.metric("Total Annual Value", f"£{total:.1f} million")
        st.dataframe(
            df[["service", "annual_value_million"]].rename(
                columns={"service": "Ecosystem Service", "annual_value_million": "£M / year"}
            ),
            use_container_width=True, hide_index=True,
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
        "Ecosystem Service": ["Wetlands (Flood Control)", "Trees (Cooling)",
                              "Green Spaces (Wellbeing)", "Urban Vegetation (Air Quality)"],
        "Nature-based value (£M/yr)": [5.4, 2.1, 8.2, 3.1],
        "Engineering replacement cost (£M/yr)": [22.0, 8.5, 35.0, 12.0],
    })
    alternatives["Saving from nature (£M/yr)"] = (
        alternatives["Engineering replacement cost (£M/yr)"] - alternatives["Nature-based value (£M/yr)"]
    )
    st.dataframe(alternatives, use_container_width=True, hide_index=True)

# ============================================================
# URBAN SYMBIOSIS NETWORK
# ============================================================

elif page == "🔗 Urban Symbiosis Network":
    st.title("🔗 Urban Symbiosis Network")
    st.markdown(
        "The heart of the platform. In nature, symbiosis means different species helping each other survive. "
        "In cities, we can create the same thing — connecting businesses, organisations, and communities "
        "so one's waste becomes another's resource."
    )
    st.divider()

    st.subheader("Known Urban Symbiosis Opportunities")
    st.caption("Businesses and communities can discover partnerships that benefit everyone.")

    partnerships = pd.DataFrame({
        "By-product / Waste": [
            "Restaurant food waste", "Greywater (sinks, showers)", "Building heat waste",
            "Brewery spent grain", "Coffee grounds", "Cardboard packaging",
            "Surplus food (markets, cafes)", "Office paper & printing waste",
        ],
        "→ New Resource For": [
            "Community composting hubs", "Garden & toilet irrigation", "District heating for homes",
            "Local bakeries / urban farms", "Compost or mushroom growing", "Local reprocessing businesses",
            "Community fridges / food banks", "Paper recycling mills",
        ],
        "CO₂ Impact": ["High", "Medium", "High", "Medium", "Low", "Medium", "Low", "Medium"],
        "Economic Benefit": ["High", "Medium", "High", "Medium", "Low", "Medium", "High", "Low"],
    })
    st.dataframe(partnerships, use_container_width=True, hide_index=True)

    st.divider()
    st.subheader("Featured Chain: Restaurant Food Waste → Local Food Production")
    st.caption("Follow one waste stream through the city's circular economy")

    chain = [
        ("🍽️", "Restaurant & household food waste", "Collected nightly instead of sent to landfill — an untapped resource"),
        ("🏭", "Community composting hub", "Processed into rich compost over 6–8 weeks at a local facility"),
        ("🌱", "Urban gardens & allotments", "Compost improves soil health — enabling fresh local produce"),
        ("🏪", "Local food market", "Residents buy local — shorter supply chains, less packaging"),
        ("🚛", "Fewer delivery lorries", "Local sourcing cuts long-distance transport significantly"),
        ("🌍", "Reduced transport emissions", "Measurable CO₂ reduction across the city's food system"),
    ]

    for i, (icon, title, desc) in enumerate(chain):
        ca, cb = st.columns([1, 9])
        with ca:
            st.markdown(f"### {icon}")
        with cb:
            st.markdown(f"**{title}**  \n{desc}")
        if i < len(chain) - 1:
            st.markdown("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;⬇️")

    st.divider()
    st.subheader("Find Your Partnership")
    st.caption("Tell us what your business or community produces as a by-product.")

    resource = st.selectbox("What does your organisation produce as a by-product or surplus?", [
        "Food / organic waste", "Heat or steam", "Greywater", "Cardboard or paper",
        "Wood or timber offcuts", "Metal scrap", "Cooking oil or fats",
        "Surplus prepared food", "Plastic offcuts",
    ])

    suggestions = {
        "Food / organic waste":   ["Community composting hubs", "Urban farm networks",
                                   "Animal feed suppliers (approved routes)", "Anaerobic digestion / biogas facilities"],
        "Heat or steam":          ["District heating networks", "Greenhouse and polytunnel growers",
                                   "Swimming pools and leisure centres"],
        "Greywater":              ["Market gardeners and allotments", "Car washes (treated greywater)",
                                   "Street and park cleaning services"],
        "Cardboard or paper":     ["Local recycling processors", "Schools (arts and crafts)",
                                   "Packaging reuse schemes", "Community composting (non-glossy card)"],
        "Wood or timber offcuts": ["Community workshops and makerspaces", "Schools and colleges",
                                   "Furniture upcyclers", "Community garden raised beds"],
        "Metal scrap":            ["Local metal recyclers", "Sculptors and artists",
                                   "Engineering and vocational schools"],
        "Cooking oil or fats":    ["Biodiesel producers", "Soap makers", "Approved animal feed processors"],
        "Surplus prepared food":  ["Community fridges", "Food banks and shelters",
                                   "Staff and volunteer meals", "School breakfast clubs"],
        "Plastic offcuts":        ["Plastic recycling processors", "3D printing co-operatives",
                                   "Schools (design and technology)"],
    }

    st.success("**Suggested partners in the network:**")
    for s in suggestions.get(resource, []):
        st.write(f"• {s}")

# ============================================================
# ECOSCORE
# ============================================================

elif page == "⭐ EcoScore":
    st.title("⭐ EcoScore")
    st.markdown(
        "Every neighbourhood receives a sustainability score based on five dimensions: "
        "water efficiency, waste circularity, climate resilience, sustainable behaviour, and ecosystem contributions."
    )
    st.divider()

    DIMS   = ["water_efficiency", "waste_circularity", "climate_resilience",
              "sustainable_behaviour", "ecosystem_contributions"]
    LABELS = ["Water Efficiency", "Waste Circularity", "Climate Resilience",
              "Sustainable Behaviour", "Ecosystem Contributions"]

    df = load_neighbourhoods()

    selected = st.selectbox("Select a neighbourhood", df["name"].tolist())
    row = df[df["name"] == selected].iloc[0]

    col1, col2 = st.columns([1, 2])
    with col1:
        score = row["ecoscore"]
        badge = ("🟢 Excellent" if score >= 80 else
                 "🟡 Good"      if score >= 65 else
                 "🟠 Developing" if score >= 50 else
                 "🔴 Needs Improvement")
        st.metric("Overall EcoScore", f"{score:.0f} / 100")
        st.caption(badge)
        st.write("")
        for dim, label in zip(DIMS, LABELS):
            s = int(row[dim])
            dot = "🟢" if s >= 75 else "🟡" if s >= 50 else "🔴"
            st.write(f"{dot} **{label}**: {s} / 100")

    with col2:
        dim_df = pd.DataFrame({"Dimension": LABELS, "Score": [int(row[d]) for d in DIMS]})
        st.bar_chart(dim_df.set_index("Dimension"))

    st.divider()
    st.subheader("All Neighbourhoods")
    display = df[["name", "ecoscore"] + DIMS].copy()
    display.columns = ["Neighbourhood", "EcoScore"] + LABELS
    display = display.sort_values("EcoScore", ascending=False).reset_index(drop=True)
    display.index += 1
    st.dataframe(display, use_container_width=True)

    st.divider()
    st.subheader("What Each Dimension Measures")
    explanations = {
        "Water Efficiency":       "Household and business water consumption relative to city averages, investment in water recycling, and leak reduction.",
        "Waste Circularity":      "Recycling rates, food waste composting participation, repair café attendance, and sharing economy engagement.",
        "Climate Resilience":     "Urban green cover percentage, flood risk preparedness, renewable energy uptake, and building insulation standards.",
        "Sustainable Behaviour":  "Active travel rates, local food purchasing, energy efficiency measures, and community participation in sustainability schemes.",
        "Ecosystem Contributions":"Tree canopy cover, biodiversity survey results, community growing spaces, and green or living roof coverage.",
    }
    for label, desc in explanations.items():
        st.info(f"**{label}**: {desc}")

# ============================================================
# CITY SIMULATION ENGINE
# ============================================================

elif page == "🏙️ City Simulation Engine":
    st.title("🏙️ City Simulation Engine")
    st.markdown(
        "Test city policies before implementation. "
        "The app estimates the environmental and economic outcomes of different policy combinations.\n\n"
        "*\"What if 30% of residents switched to public transport?\"*  \n"
        "*\"What if every new building harvested rainwater?\"*  \n"
        "*\"What if 50% of food waste was composted?\"*"
    )
    st.divider()

    st.caption("Greenfield City baseline: 150,000 residents · 500,000 t CO₂/yr · 15,000 ML water/yr · 150,000 t waste/yr")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("🚗 Transport")
        transport_shift = st.slider("% residents switching to public transport or active travel", 0, 80, 0)
        ev_pct          = st.slider("% of vehicles that are electric", 0, 100, 10)

        st.subheader("🏗️ Buildings")
        rainwater_pct   = st.slider("% of buildings with rainwater harvesting", 0, 100, 0)
        green_roofs_pct = st.slider("% of flat roofs converted to green roofs", 0, 100, 0)
        insulation_pct  = st.slider("% of pre-2000 buildings retrofitted with insulation", 0, 100, 0)

    with col2:
        st.subheader("♻️ Waste & Food")
        composting_pct  = st.slider("% of food waste composted (baseline 15%)", 0, 100, 15)
        recycling_pct   = st.slider("Recycling rate, % (baseline 42%)", 0, 100, 42)
        local_food_pct  = st.slider("% of food purchased locally (baseline 10%)", 0, 100, 10)

        st.subheader("🌱 Green Infrastructure")
        trees_k  = st.slider("New trees planted (thousands)", 0, 50, 0)
        solar_pct = st.slider("% of suitable rooftops with solar panels (baseline 5%)", 0, 100, 5)

    B_CO2          = 500_000
    B_TRANSPORT_CO2= 200_000
    B_WATER        = 15_000
    B_WASTE        = 150_000
    B_ENERGY_COST  = 45_000_000

    saved_transport  = B_TRANSPORT_CO2 * (transport_shift / 100) * 0.70
    saved_ev         = B_TRANSPORT_CO2 * (ev_pct / 100) * 0.28
    saved_insulation = B_CO2 * 0.30 * (insulation_pct / 100) * 0.25
    saved_local_food = B_CO2 * 0.10 * ((local_food_pct - 10) / 100) * 0.40
    saved_solar      = B_CO2 * 0.20 * ((solar_pct - 5) / 100) * 0.50
    saved_trees      = trees_k * 1000 * 0.021
    total_co2_saved  = max(0, saved_transport + saved_ev + saved_insulation +
                           saved_local_food + saved_solar + saved_trees)
    co2_pct = total_co2_saved / B_CO2 * 100

    water_saved    = B_WATER * (rainwater_pct / 100) * 0.08
    waste_diverted = max(0, B_WASTE * ((composting_pct - 15) / 100) * 0.30 +
                         B_WASTE * ((recycling_pct - 42) / 100) * 0.50)
    energy_saved   = B_ENERGY_COST * (
        insulation_pct / 100 * 0.15 + solar_pct / 100 * 0.10 + green_roofs_pct / 100 * 0.02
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

# ============================================================
# COMMUNITY CHALLENGES
# ============================================================

elif page == "🏆 Community Challenges":
    st.title("🏆 Community Challenges")
    st.markdown("Neighbourhoods compete to improve their EcoScores through real community actions.")
    st.divider()

    DIMS   = ["water_efficiency", "waste_circularity", "climate_resilience",
              "sustainable_behaviour", "ecosystem_contributions"]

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
        ("💧", "Water Efficiency",      "Install community water butts · fix leaky public taps · run a water audit",         "+Water score"),
        ("♻️", "Waste Circularity",     "Launch a composting scheme · open a repair café · start a sharing library",          "+Waste score"),
        ("🌡️", "Climate Resilience",   "Plant street trees · install green roofs · join a community solar co-op",             "+Climate score"),
        ("🚲", "Sustainable Behaviour", "Organise a car-free day · create a safe cycling map · start a tool library",          "+Behaviour score"),
        ("🦋", "Ecosystem Contributions","Sow a wildflower meadow · put up bird and bat boxes · survey local wildlife",        "+Ecosystem score"),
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

    new_water     = min(100, row["water_efficiency"]        + (3 if water_act    else 0))
    new_waste     = min(100, row["waste_circularity"]       + (5 if compost_act  else 0))
    new_climate   = min(100, row["climate_resilience"]      + (4 if trees_act    else 0))
    new_behaviour = min(100, row["sustainable_behaviour"]   + (4 if cycling_act  else 0))
    new_ecosystem = min(100, row["ecosystem_contributions"] + (3 if trees_act    else 0) + (5 if wildlife_act else 0))

    new_score   = (new_water + new_waste + new_climate + new_behaviour + new_ecosystem) / 5
    improvement = new_score - row["ecoscore"]

    if improvement > 0:
        st.success(
            f"These actions would raise **{neighbourhood}**'s EcoScore from "
            f"**{row['ecoscore']:.0f}** to **{new_score:.1f}** (+{improvement:.1f} points)! "
            f"{'🎉 Challenge goal reached!' if improvement >= 5 else 'Keep adding actions to reach the 5-point goal.'}"
        )
    else:
        st.info("Select community actions above to see how they improve your EcoScore this month.")
