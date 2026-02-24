from abc import ABC, abstractmethod
from typing import List, Optional

class RecipeRepository(ABC):
    @abstractmethod
    def save(self, recipe: 'Recipe') -> None:
        pass

    @abstractmethod
    def get_all(self) -> List['Recipe']:
        pass

    @abstractmethod
    def find_by_ingredients(self, ingredient_names: List[str]) -> Optional['Recipe']:
        pass
