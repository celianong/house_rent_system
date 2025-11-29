"""
Core business logic for the house rental system.
"""

from __future__ import annotations

from typing import List, Optional

from models import House
from my_tools import read_str, read_confirm_select


class HouseManager:
    """Manages all operations related to rental houses."""

    def __init__(self) -> None:
        # List of all houses stored in memory
        self.houses: List[House] = []
        # Auto-incrementing id counter
        self._id_counter: int = 0
        # Seed initial data for testing
        self._seed_data()

    # ===== Internal helper methods =====

    def _next_id(self) -> int:
        """Return the next unique house id."""
        self._id_counter += 1
        return self._id_counter

    def _seed_data(self) -> None:
        """Insert a sample house record for quick testing."""
        self.add_house_core(
            owner_name="Tim",
            phone="113",
            address="Haidian",
            rent=800,
            status="available",
        )

    def _find_by_id(self, house_id: int) -> Optional[House]:
        """
        Return the house with the given id, or None if not found.

        :param house_id: The house id to search for.
        """
        for house in self.houses:
            if house.id == house_id:
                return house
        return None

    # ===== Core data operations (no user interaction) =====

    def add_house_core(
        self,
        owner_name: str,
        phone: str,
        address: str,
        rent: int,
        status: str,
    ) -> House:
        """
        Add a new house to the internal list.

        This method is separated from interactive input so it can be reused
        in tests or other parts of the program.

        :return: The created House instance.
        """
        house_id = self._next_id()
        house = House(
            id=house_id,
            owner_name=owner_name,
            phone=phone,
            address=address,
            rent=rent,
            status=status,
        )
        self.houses.append(house)
        return house

    # ===== Interactive operations (with user input/output) =====

    def add_house(self) -> None:
        """Interactively add a new house based on user input."""
        print("Add House".center(40, "="))
        owner_name = input("Owner name: ")
        phone = input("Phone: ")
        address = input("Address: ")

        while True:
            rent_str = input("Monthly rent: ")
            try:
                rent = int(rent_str)
                break
            except ValueError:
                print("Rent must be a number. Please try again.")

        status = input("Status (available/rented): ")

        house = self.add_house_core(owner_name, phone, address, rent, status)
        print(f"House added successfully. New house id: {house.id}".center(40, "="))

    def list_houses(self) -> None:
        """Print a table with all houses."""
        print("House List".center(80, "="))
        if not self.houses:
            print("No houses available yet.")
            return

        print("ID\tOwner\t\tPhone\t\tAddress\t\tRent\t\tStatus")
        for h in self.houses:
            print(
                f"{h.id}\t{h.owner_name}\t\t{h.phone}\t\t"
                f"{h.address}\t\t{h.rent}\t\t{h.status}"
            )
        print("End of list".center(80, "="))

    def find_house(self) -> None:
        """Find and display a house by id."""
        print("Find House".center(40, "="))
        try:
            find_id = int(input("Enter house id to search: "))
        except ValueError:
            print("House id must be a number.")
            return

        house = self._find_by_id(find_id)
        if house:
            print("ID\tOwner\t\tPhone\t\tAddress\t\tRent\t\tStatus")
            print(
                f"{house.id}\t{house.owner_name}\t\t{house.phone}\t\t"
                f"{house.address}\t\t{house.rent}\t\t{house.status}"
            )
        else:
            print(f"No house found with id {find_id}.")

    def delete_house(self) -> None:
        """Delete a house by id after confirmation."""
        print("Delete House".center(40, "="))
        try:
            del_id = int(input("Enter house id to delete (-1 to cancel): "))
        except ValueError:
            print("House id must be a number.")
            return

        if del_id == -1:
            print("Deletion cancelled.".center(40, "="))
            return

        print("Are you sure you want to delete this house?")
        choice = read_confirm_select()
        if choice == "y":
            house = self._find_by_id(del_id)
            if house:
                self.houses.remove(house)
                print("House deleted successfully.".center(40, "="))
            else:
                print("House id does not exist. Deletion failed.".center(40, "="))
        else:
            print("Deletion cancelled.".center(40, "="))

    def update_house(self) -> None:
        """Update fields of an existing house."""
        print("Update House".center(40, "="))
        try:
            update_id = int(input("Enter house id to update (-1 to cancel): "))
        except ValueError:
            print("House id must be a number.")
            return

        if update_id == -1:
            print("Update cancelled.".center(40, "="))
            return

        house = self._find_by_id(update_id)
        if not house:
            print("No house found with the given id.".center(40, "="))
            return

        # Use helper to keep old value when user presses Enter
        house.owner_name = read_str(
            f"Owner name ({house.owner_name}): ", house.owner_name
        )
        house.phone = read_str(
            f"Phone ({house.phone}): ", house.phone
        )
        house.address = read_str(
            f"Address ({house.address}): ", house.address
        )

        while True:
            rent_input = read_str(
                f"Monthly rent ({house.rent}): ", str(house.rent)
            )
            try:
                house.rent = int(rent_input)
                break
            except ValueError:
                print("Rent must be a number. Please try again.")

        house.status = read_str(
            f"Status ({house.status}): ", house.status
        )
        print("House updated successfully.".center(40, "="))

    def exit_system(self) -> bool:
        """
        Ask the user to confirm whether they want to exit the system.

        :return: True if the user confirms exit, False otherwise.
        """
        print("Are you sure you want to exit?")
        choice = read_confirm_select()
        return choice == "y"
