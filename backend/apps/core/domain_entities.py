from dataclasses import dataclass
from typing import List, Optional

@dataclass
class Effect:
    type: str
    power: float
    duration: int

@dataclass
class Ingredient:
    id: str
    name: str
    description: str
    rarity: str
    icon: str
    effects: List[Effect]

@dataclass
class Recipe:
    id: str
    name: str
    is_unusual: bool
    custom_name: str
    effects: List[Effect]
    ingredients: List[str]
    hearts_recovered: float

@dataclass
class CookingResult:
    recipe: Recipe
    discovered_new: bool
