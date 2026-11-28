import pandas as pd
from datetime import date
import os

DATA_FILE = "activity_data.csv"


def load_data():
    if os.path.exists(DATA_FILE):
        return pd.read_csv(DATA_FILE)

    return pd.DataFrame(columns=[
        "Date", "Name", "Steps", "Distance_km",
        "Duration_min", "Calories"
    ])


def calculate_calories(steps, weight):
    # Rough walking-calorie estimate, not a medical measurement.
    distance = steps * 0.415 / 1000
    calories = distance * weight * 0.5
    return calories


def add_activity():
    print("\n--- Record Daily Activity ---")

    name = input("Enter your name: ").strip()

    if not name:
        print("Name cannot be empty.")
        return

    try:
        steps = int(input("Enter today's steps: "))
        weight = float(input("Enter your weight (kg): "))
        duration = float(input("Enter walking duration (minutes): "))

        if steps < 0 or weight <= 0 or duration < 0:
            print("Please enter valid positive values.")
            return

        distance = steps * 0.415 / 1000
        calories = calculate_calories(steps, weight)

        record = {
            "Date": str(date.today()),
            "Name": name,
            "Steps": steps,
            "Distance_km": round(distance, 2),
            "Duration_min": duration,
            "Calories": round(calories, 2)
        }

        df = load_data()
        df = pd.concat([df, pd.DataFrame([record])], ignore_index=True)
        df.to_csv(DATA_FILE, index=False)

        print("\nActivity saved successfully!")
        print(f"Distance: {distance:.2f} km")
        print(f"Estimated calories: {calories:.2f} kcal")

    except ValueError:
        print("Invalid input. Please enter numeric values where required.")


def view_history():
    df = load_data()

    if df.empty:
        print("\nNo activity records found.")
        return

    print("\n--- Activity History ---")
    print(df.to_string(index=False))


GOAL_FILE = "daily_goal.txt"


def get_daily_goal():
    if os.path.exists(GOAL_FILE):
        with open(GOAL_FILE, "r") as file:
            return int(file.read())

    return 10000  # Default goal


def change_daily_goal():
    try:
        current_goal = get_daily_goal()
        print(f"\nYour current daily goal: {current_goal:,} steps")

        new_goal = int(input("Enter your new daily goal: "))

        if new_goal <= 0:
            print("Goal must be greater than zero.")
            return

        with open(GOAL_FILE, "w") as file:
            file.write(str(new_goal))

        print(f"Daily goal updated to {new_goal:,} steps!")

    except ValueError:
        print("Please enter a valid whole number.")