from abc import ABC, abstractmethod
import random

class NamingStrategy(ABC):
    @abstractmethod
    def generate(self, ingredient_names: list[str]) -> str:
        pass

class NormalNamingStrategy(NamingStrategy):
    def generate(self, ingredient_names: list[str]) -> str:
        # Lógica simplificada basada en el primer ingrediente o una mezcla
        if not ingredient_names:
            return "Plato Misterioso"
        
        main = ingredient_names[0]
        if "Meat" in main:
            return f"Estofado de {main} Ahumada"
        if "Herb" in main or "Safflina" in main:
            return f"Sopa de {main} del Bosque"
        if "Pepper" in main or "Shroom" in main:
            return f"Salteado de {main} Picante"
        
        return f"Delicia de {main}"

class UnusualNamingStrategy(NamingStrategy):
    def generate(self, ingredient_names: list[str]) -> str:
        options = [
            "Potaje del Guerrero Confundido",
            "Guiso Existencial de la Pradera",
            "Caldo Misterioso que Huele a Aventura",
            "Elixir del Bokoblin Arrepentido",
            "Sopa de la Luna Carmesí",
            "Mezcla de la Montaña Olvidada"
        ]
        return random.choice(options)

class NamingStrategyFactory:
    @staticmethod
    def get_strategy(is_unusual: bool) -> NamingStrategy:
        if is_unusual:
            return UnusualNamingStrategy()
        return NormalNamingStrategy()
