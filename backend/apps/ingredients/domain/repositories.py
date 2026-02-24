from abc import ABC, abstractmethod
from typing import List, Optional
from .entities import Ingredient

class IngredientRepository(ABC):
    @abstractmethod
    def get_all(self) -> List[Ingredient]:
        pass

    @abstractmethod
    def get_by_id(self, ingredient_id: str) -> Optional[Ingredient]:
        pass

    @abstractmethod
    def get_by_names(self, names: List[str]) -> List[Ingredient]:
        pass
