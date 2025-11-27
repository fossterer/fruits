"""In-memory database for fruits (temporary storage).

This module provides a simple in-memory database. When implementing a real database,
replace this with SQLAlchemy, MongoDB, or similar persistent storage.
"""

from models import Fruit

# Temporary in-memory storage
memory_db = {"fruits": []}


def get_all_fruits() -> list[Fruit]:
    """Retrieve all fruits from the database."""
    return memory_db["fruits"]


def add_fruit(fruit: Fruit) -> Fruit:
    """Add a new fruit to the database and return it."""
    memory_db["fruits"].append(fruit)
    return memory_db["fruits"][-1]
