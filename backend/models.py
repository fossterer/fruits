"""Pydantic models for request/response validation."""

from typing import List
from pydantic import BaseModel


class Fruit(BaseModel):
    """Individual fruit data model."""
    name: str


class Fruits(BaseModel):
    """Collection of fruits for list responses."""
    fruits: List[Fruit]
