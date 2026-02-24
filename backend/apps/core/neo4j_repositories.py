from apps.core.neo4j_nodes import IngredientNode, EffectNode, RecipeNode
from apps.core.domain_entities import Ingredient, Effect, Recipe
from apps.ingredients.domain.repositories import IngredientRepository
from apps.recipes.domain.repositories import RecipeRepository
from typing import List, Optional

class Neo4jIngredientRepository(IngredientRepository):
    def _to_entity(self, node: IngredientNode) -> Ingredient:
        effects = [
            Effect(type=e.type, power=e.power, duration=e.duration)
            for e in node.effects.all()
        ]
        return Ingredient(
            id=node.uid,
            name=node.name,
            description=node.description,
            rarity=node.rarity,
            icon=node.icon,
            effects=effects
        )

    def get_all(self) -> List[Ingredient]:
        return [self._to_entity(node) for node in IngredientNode.nodes.all()]

    def get_by_id(self, ingredient_id: str) -> Optional[Ingredient]:
        node = IngredientNode.nodes.get_or_none(uid=ingredient_id)
        return self._to_entity(node) if node else None

    def get_by_names(self, names: List[str]) -> List[Ingredient]:
        nodes = IngredientNode.nodes.filter(name__in=names)
        return [self._to_entity(node) for node in nodes]

class Neo4jRecipeRepository(RecipeRepository):
    def save(self, recipe: Recipe) -> None:
        node = RecipeNode(
            uid=recipe.id,
            name=recipe.name,
            is_unusual=recipe.is_unusual,
            custom_name=recipe.custom_name,
            hearts_recovered=recipe.hearts_recovered
        ).save()
        
        for ing_name in recipe.ingredients:
            ing_node = IngredientNode.nodes.get_or_none(name=ing_name)
            if ing_node:
                node.ingredients.connect(ing_node)
        
        for effect in recipe.effects:
            eff_node = EffectNode.nodes.get_or_none(type=effect.type)
            if not eff_node:
                eff_node = EffectNode(type=effect.type, power=effect.power, duration=effect.duration).save()
            node.effects.connect(eff_node)

    def get_all(self) -> List[Recipe]:
        return [Recipe(
            id=node.uid,
            name=node.name,
            is_unusual=node.is_unusual,
            custom_name=node.custom_name,
            effects=[],
            ingredients=[],
            hearts_recovered=node.hearts_recovered
        ) for node in RecipeNode.nodes.all()]

    def find_by_ingredients(self, ingredient_names: List[str]) -> Optional[Recipe]:
        return None
