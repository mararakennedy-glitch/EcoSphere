# 🌿 EcoSphere — School Green Score Tracker

A gamified Streamlit app for tracking student eco-actions, earning points, and competing on a green leaderboard by individual, house, and class.

## Features

- **Log eco-actions** — students pick their name and a daily green action to earn points
- **Streak tracking** — earn a 🔥 streak for consecutive days of logging
- **Leaderboard** — compare scores by individual, house, or class
- **My Stats** — personal dashboard with weekly history chart

## How to run

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Run the app:
   ```
   streamlit run streamlit_app.py
   ```

The app opens at `http://localhost:8501`.

## Data files

| File | Description |
|------|-------------|
| `data/students.csv` | Student roster with house and class |
| `data/action_types.csv` | Eco-actions and their point values |
| `data/actions_log.csv` | Running log of submitted actions (grows over time) |
