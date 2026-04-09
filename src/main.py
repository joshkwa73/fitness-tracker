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
    print(f'"{workout}" added successfully.')


def view_workouts(workouts):
    if not workouts:
        print("No workouts logged yet.")
        return

    print("\nLogged Workouts:")
    for index, workout in enumerate(workouts, start=1):
        print(f"{index}. {workout}")


def main():
    workouts = []

    while True:
        display_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_workout(workouts)
        elif choice == "2":
            view_workouts(workouts)
        elif choice == "3":
            print("Goodbye.")
            break
        else:
            print("Invalid option. Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()