from rest_framework import serializers

class EffectSerializer(serializers.Serializer):
    type = serializers.CharField()
    power = serializers.FloatField()
    duration = serializers.IntegerField()

class IngredientSerializer(serializers.Serializer):
    id = serializers.CharField()
    name = serializers.CharField()
    description = serializers.CharField()
    rarity = serializers.CharField()
    icon = serializers.CharField()
    effects = EffectSerializer(many=True)

class RecipeSerializer(serializers.Serializer):
    id = serializers.CharField()
    name = serializers.CharField()
    is_unusual = serializers.BooleanField()
    custom_name = serializers.CharField()
    effects = EffectSerializer(many=True)
    ingredients = serializers.ListField(child=serializers.CharField())
    hearts_recovered = serializers.FloatField()

class CookingResultSerializer(serializers.Serializer):
    recipe = RecipeSerializer()
    discovered_new = serializers.BooleanField()
