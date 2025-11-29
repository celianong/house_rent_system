from dataclasses import dataclass


@dataclass
class House:
    """
    Data model representing a rental house.
    """
    id: int
    owner_name: str
    phone: str
    address: str
    rent: int
    status: str  # "available" or "rented"
