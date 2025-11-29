"""
Entry point for the house rental system.
"""

from house_manager import HouseManager


def show_menu() -> None:
    """Display the main menu."""
    print()
    print("House Rental System".center(40, "="))
    print("\t1 Add    House")
    print("\t2 Find   House")
    print("\t3 Delete House")
    print("\t4 Update House")
    print("\t5 List   Houses")
    print("\t6 Exit")


def main() -> None:
    """Main program loop."""
    manager = HouseManager()

    while True:
        show_menu()
        choice = input("Please enter your choice (1-6): ").strip()
        if choice == "1":
            manager.add_house()
        elif choice == "2":
            manager.find_house()
        elif choice == "3":
            manager.delete_house()
        elif choice == "4":
            manager.update_house()
        elif choice == "5":
            manager.list_houses()
        elif choice == "6":
            if manager.exit_system():
                print("You exited the program. See you next time!")
                break
        else:
            print("Invalid input. Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()
