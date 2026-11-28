from tracker import add_activity, view_history, change_daily_goal
from tracker import add_activity, view_history
from analytics import show_analytics
from visualization import show_graph


def main():
    while True:
        print("\n" + "=" * 40)
        print("      DAILY STEPS & CALORIE TRACKER")
        print("=" * 40)

        print("1. Record daily activity")
        print("2. View activity history")
        print("3. View analytics")
        print("4. View graphs")
        print("5. Change daily step goal")
        print("6. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_activity()

        elif choice == "2":
            view_history()

        elif choice == "3":
            show_analytics()

        elif choice == "4":
            show_graph()

        elif choice == "5":
            print("\nThank you for using the tracker!")
            break

        elif choice == "5":
            change_daily_goal()

        elif choice == "6":
            print("\nThank you for using the tracker!")
            break

        else:
            print("Invalid choice. Please select 1-5.")


if __name__ == "__main__":
    main()