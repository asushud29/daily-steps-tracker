from tracker import get_daily_goal
import pandas as pd
import numpy as np
from tracker import load_data


def show_analytics():
    df = load_data()

    if df.empty:
        print("\nNo data available for analysis.")
        return

    steps = np.array(df["Steps"], dtype=float)
    calories = np.array(df["Calories"], dtype=float)

    print("\n========== ACTIVITY ANALYTICS ==========")

    print(f"Total recorded days: {len(df)}")
    print(f"Total steps: {np.sum(steps):,.0f}")
    print(f"Average steps: {np.mean(steps):,.0f}")
    print(f"Maximum steps: {np.max(steps):,.0f}")
    print(f"Minimum steps: {np.min(steps):,.0f}")
    print(f"Average calories: {np.mean(calories):.2f} kcal")

    goal = get_daily_goal()
    achieved = np.sum(steps >= goal)

    print(f"Days goal achieved: {achieved}")
    print(f"Goal achievement rate: {achieved / len(steps) * 100:.1f}%")

    # Pandas analysis
    df["Date"] = pd.to_datetime(df["Date"])
    weekly = df.groupby(df["Date"].dt.to_period("W"))["Steps"].mean()

    print("\nWeekly average steps:")
    print(weekly.to_string())
