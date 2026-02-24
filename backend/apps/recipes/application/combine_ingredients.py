from uuid import uuid4
from apps.ingredients.domain.repositories import IngredientRepository
from apps.recipes.domain.repositories import RecipeRepository
from apps.core.domain_entities import Recipe, CookingResult, Effect
from .validation_chain import MinIngredientsValidator, MaxIngredientsValidator, DuplicateIngredientValidator
from ..domain.naming_strategies import NamingStrategyFactory

class CombineIngredientsUseCase:
    def __init__(self, ingredient_repo: IngredientRepository, recipe_repo: RecipeRepository):
        self.ingredient_repo = ingredient_repo
        self.recipe_repo = recipe_repo
        
        # Setup validation chain
        self.validator = MinIngredientsValidator()
        self.validator.set_next(MaxIngredientsValidator()).set_next(DuplicateIngredientValidator())

    def execute(self, ingredient_names: list[str]) -> CookingResult:
        # 1. Validation
        validation = self.validator.validate(ingredient_names)
        if not validation.is_valid:
            raise ValueError(validation.message)

        # 2. Get ingredients
        ingredients = self.ingredient_repo.get_by_names(ingredient_names)
        if len(ingredients) != len(ingredient_names):
            missing = set(ingredient_names) - set(i.name for i in ingredients)
            raise ValueError(f"Ingredientes no encontrados: {', '.join(missing)}")

        # 3. Calculate effects
        combined_effects_dict = {}
        hearts_recovered = 0.0
        
        for ing in ingredients:
            for effect in ing.effects:
                if effect.type == "health":
                    hearts_recovered += effect.power
                else:
                    if effect.type not in combined_effects_dict:
                        combined_effects_dict[effect.type] = {"power": 0.0, "duration": 0}
                    
                    combined_effects_dict[effect.type]["power"] += effect.power
                    combined_effects_dict[effect.type]["duration"] = max(
                        combined_effects_dict[effect.type]["duration"], effect.duration
                    )

        combined_effects = [
            Effect(type=t, power=v["power"], duration=v["duration"])
            for t, v in combined_effects_dict.items()
        ]

        # 4. Determine if unusual
        is_unusual = self._check_if_unusual(ingredients)

        # 5. Generate name
        name_strategy = NamingStrategyFactory.get_strategy(is_unusual)
        custom_name = name_strategy.generate(ingredient_names)

        # 6. Create recipe object
        recipe = Recipe(
            id=str(uuid4()),
            name=custom_name,
            is_unusual=is_unusual,
            custom_name=custom_name,
            effects=combined_effects,
            ingredients=ingredient_names,
            hearts_recovered=hearts_recovered
        )

        # 7. Check if already exists or save new
        existing_recipe = self.recipe_repo.find_by_ingredients(ingredient_names)
        discovered_new = False
        if not existing_recipe:
            self.recipe_repo.save(recipe)
            discovered_new = True
        else:
            recipe = existing_recipe

        return CookingResult(recipe=recipe, discovered_new=discovered_new)

    def _check_if_unusual(self, ingredients) -> bool:
        # Una mezcla es "inusual" cuando: combina partes de monstruo con frutas, 
        # o más de 3 categorías distintas.
        rarities = [i.rarity for i in ingredients]
        # logic for "monster parts" vs "fruits" could be based on tags if added, 
        # for now let's use a simple subset of rarities or categories
        # Let's assume rarity "monster" exists for seeds
        has_monster = any("monster" in i.rarity.lower() for i in ingredients)
        has_food = any("food" in i.rarity.lower() or "fruit" in i.rarity.lower() for i in ingredients)
        
        if has_monster and has_food:
            return True
            
        # Categories placeholder logic
        # categories = set(i.category for i in ingredients)
        # if len(categories) > 3: return True
        
        return False
