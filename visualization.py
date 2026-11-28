from tracker import get_daily_goal
import matplotlib.pyplot as plt
from tracker import load_data


def show_graph():
    df = load_data()

    if df.empty:
        print("\nNo data available to visualize.")
        return

    df["Date"] = df["Date"].astype(str)

    plt.figure(figsize=(10, 5))

    plt.bar(df["Date"], df["Steps"], label="Daily Steps")

    plt.axhline(
        y=get_daily_goal(),
        linestyle="--",
        label=f"Daily Goal ({get_daily_goal():,})"
    )

    plt.xlabel("Date")
    plt.ylabel("Number of Steps")
    plt.title("Daily Steps Tracker")
    plt.xticks(rotation=45)
    plt.legend()
    plt.tight_layout()

    plt.show()

    # Calories graph
    plt.figure(figsize=(10, 5))
    plt.plot(df["Date"], df["Calories"], marker="o")

    plt.xlabel("Date")
    plt.ylabel("Estimated Calories (kcal)")
    plt.title("Daily Estimated Calories Burned")
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.show()