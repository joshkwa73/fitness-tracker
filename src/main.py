def display_menu():
    print("\n=== Fitness Tracker ===")
    print("1. Add workout")
    print("2. View workouts")
    print("3. Quit")


def add_workout(workouts):
    workout = input("Enter workout name: ").strip()

    if workout == "":
        print("Workout name cannot be empty.")
        return

    workouts.append(workout)
    print(f'Workout "{workout}" added successfully.')


def view_workouts(workouts):
    print("\n=== Logged Workouts ===")

    if not workouts:
        print("No workouts logged yet.")
        return

    for index, workout in enumerate(workouts, start=1):
        print(f"{index}. {workout}".title())


def main():
    workouts = []

    while True:
        display_menu()
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            add_workout(workouts)
        elif choice == "2":
            view_workouts(workouts)
        elif choice == "3":
            print("Exiting Fitness Tracker. Goodbye.")
            break
        else:
            print("Invalid option. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()