from neomodel import StructuredNode, StringProperty, FloatProperty, IntegerProperty, BooleanProperty, RelationshipTo, DateTimeProperty

class EffectNode(StructuredNode):
    type = StringProperty(unique_index=True, required=True)
    power = FloatProperty(default=0.0)
    duration = IntegerProperty(default=0)

class IngredientNode(StructuredNode):
    uid = StringProperty(unique_index=True)
    name = StringProperty(unique_index=True, required=True)
    description = StringProperty()
    rarity = StringProperty()
    icon = StringProperty()
    
    effects = RelationshipTo('EffectNode', "HAS_EFFECT")

class RecipeNode(StructuredNode):
    uid = StringProperty(unique_index=True)
    name = StringProperty(required=True)
    is_unusual = BooleanProperty(default=False)
    custom_name = StringProperty()
    hearts_recovered = FloatProperty(default=0.0)
    discovered_at = DateTimeProperty(default_now=True)
    
    ingredients = RelationshipTo('IngredientNode', "REQUIRES")
    effects = RelationshipTo('EffectNode', "PRODUCES")
