import streamlit as st
import pandas as pd
from pathlib import Path
from datetime import date, timedelta

st.set_page_config(
    page_title="School Green Score Tracker",
    page_icon="🌱",
    layout="wide",
)

DATA_DIR = Path(__file__).parent.parent / "data"

# -----------------------------------------------------------------------------
# Data loaders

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

# -----------------------------------------------------------------------------
# Core logic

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

# -----------------------------------------------------------------------------
# Aggregation helpers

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

# -----------------------------------------------------------------------------
# Load data

students_df = load_students()
action_types_df = load_action_types()
log_df = load_actions_log()

# -----------------------------------------------------------------------------
# Page

'''
# 🌱 School Green Score Tracker

Track your eco-actions, earn points, and help your house climb the leaderboard!
'''

''

tab_log, tab_board, tab_stats = st.tabs(["🌱 Log an Action", "🏆 Leaderboard", "📊 My Stats"])

# ---- Tab 1: Log an Action ---------------------------------------------------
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
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Points Earned", selected_action["points"])
        with col2:
            st.metric("Current Streak", f"{streak} day{'s' if streak != 1 else ''} 🔥")

# ---- Tab 2: Leaderboard ----------------------------------------------------
with tab_board:
    st.header("Leaderboard", divider="green")

    view = st.radio("View by", ["Individual", "House", "Class"], horizontal=True)

    if view == "Individual":
        lb_df = get_individual_leaderboard(log_df, students_df)
        st.bar_chart(lb_df.set_index("name")["points"])
        st.dataframe(
            lb_df.rename(columns={"name": "Student", "house": "House", "class": "Class", "points": "Total Points"}),
            use_container_width=True,
            hide_index=False,
        )

    elif view == "House":
        lb_df = get_house_leaderboard(log_df, students_df)
        st.bar_chart(lb_df.set_index("house")["total_points"])
        st.dataframe(
            lb_df.rename(columns={"house": "House", "total_points": "Total Points"}),
            use_container_width=True,
            hide_index=True,
        )

    else:
        lb_df = get_class_leaderboard(log_df, students_df)
        st.bar_chart(lb_df.set_index("class")["total_points"])
        st.dataframe(
            lb_df.rename(columns={"class": "Class", "total_points": "Total Points"}),
            use_container_width=True,
            hide_index=True,
        )

# ---- Tab 3: My Stats -------------------------------------------------------
with tab_stats:
    st.header("My Stats", divider="green")

    stat_name = st.selectbox("Select student", students_df["name"].tolist(), key="stats_selector")
    stat_student = students_df[students_df["name"] == stat_name].iloc[0]
    sid = int(stat_student["student_id"])

    student_log = log_df[log_df["student_id"] == sid]
    total_points = int(student_log["points"].sum())
    total_actions = len(student_log)
    streak = compute_streak(sid, log_df)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Points", total_points)
    with col2:
        st.metric("Actions Logged", total_actions)
    with col3:
        st.metric("Current Streak", f"{streak} day{'s' if streak != 1 else ''} 🔥")

    ''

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
