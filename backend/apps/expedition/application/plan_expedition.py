from apps.ingredients.domain.repositories import IngredientRepository
from apps.recipes.domain.repositories import RecipeRepository

class PlanExpeditionUseCase:
    def __init__(self, ingredient_repo: IngredientRepository, recipe_repo: RecipeRepository):
        self.ingredient_repo = ingredient_repo
        self.recipe_repo = recipe_repo

    def execute(self, goal: str, available_ingredients: list[str]) -> dict:
        # 1. Map keywords to effects
        needed_effects = self._map_goal_to_effects(goal)
        
        # 2. Query recommendations (using repository logic or direct query if needed)
        # For now, let's assume the repository can handle "find recipes with these effects"
        # Since it's Neo4j, this is where the graph shines.
        
        # This is a bit of a placeholder until the infrastructure layer is implemented
        # The logic will be: find recipes that contain the needed effects
        recommended_recipes = self.recipe_repo.get_all() # Filtered later or by repo
        
        # Simple filtering logic for now
        filtered = []
        for r in recommended_recipes:
            coverage_score = 0
            for effect in r.effects:
                if effect.type in needed_effects:
                    coverage_score += 1
            if coverage_score > 0:
                filtered.append({
                    "recipe": r,
                    "score": coverage_score
                })
        
        filtered.sort(key=lambda x: x["score"], reverse=True)

        return {
            "recommended_recipes": [f["recipe"] for f in filtered],
            "effects_covered": list(set(e.type for r in [f["recipe"] for f in filtered] for e in r.effects if e.type in needed_effects)),
            "missing_ingredients": [] # To be implemented: what ingredients help make more of these
        }

    def _map_goal_to_effects(self, goal: str) -> list[str]:
        goal = goal.lower()
        mapping = {
            "frío": "cold_resist",
            "nieve": "cold_resist",
            "montaña": "cold_resist",
            "calor": "heat_resist",
            "desierto": "heat_resist",
            "volcán": "heat_resist",
            "escalar": "stamina_up",
            "stamina": "stamina_up",
            "correr": "stamina_up",
            "pelear": "attack_up",
            "combate": "attack_up",
            "enemigos": "attack_up",
            "vida": "health",
            "corazones": "health",
            "electricidad": "shock_resist",
            "lluvia": "shock_resist"
        }
        
        effects = []
        for word, effect in mapping.items():
            if word in goal:
                effects.append(effect)
        return list(set(effects))
