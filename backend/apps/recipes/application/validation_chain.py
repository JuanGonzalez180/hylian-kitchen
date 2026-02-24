from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List, Optional

@dataclass
class ValidationResult:
    is_valid: bool
    message: str = ""

class IngredientValidator(ABC):
    def __init__(self):
        self.next_validator: Optional[IngredientValidator] = None

    def set_next(self, validator: 'IngredientValidator') -> 'IngredientValidator':
        self.next_validator = validator
        return validator

    @abstractmethod
    def validate(self, ingredients: List[str]) -> ValidationResult:
        if self.next_validator:
            return self.next_validator.validate(ingredients)
        return ValidationResult(True)

class MaxIngredientsValidator(IngredientValidator):
    def validate(self, ingredients: List[str]) -> ValidationResult:
        if len(ingredients) > 5:
            return ValidationResult(False, "Máximo 5 ingredientes permitidos.")
        return super().validate(ingredients)

class MinIngredientsValidator(IngredientValidator):
    def validate(self, ingredients: List[str]) -> ValidationResult:
        if len(ingredients) < 1:
            return ValidationResult(False, "Mínimo 1 ingrediente requerido.")
        return super().validate(ingredients)

class DuplicateIngredientValidator(IngredientValidator):
    def validate(self, ingredients: List[str]) -> ValidationResult:
        if len(set(ingredients)) != len(ingredients):
            return ValidationResult(False, "No se permiten ingredientes duplicados.")
        return super().validate(ingredients)

# Compatibility validator left for a more complex implementation if needed, 
# for now it's a placeholder following the vibe plan
class EffectCompatibilityValidator(IngredientValidator):
    def validate(self, ingredients: List[str]) -> ValidationResult:
        # Aquí se podría implementar lógica de incompatibilidad
        # Por ahora solo pasa al siguiente
        return super().validate(ingredients)
