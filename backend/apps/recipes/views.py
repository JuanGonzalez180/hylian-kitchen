from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from apps.core.serializers import CookingResultSerializer, RecipeSerializer
from .application.combine_ingredients import CombineIngredientsUseCase
from apps.core.neo4j_repositories import Neo4jIngredientRepository, Neo4jRecipeRepository

class CombineIngredientsView(APIView):
    def post(self, request):
        ingredient_names = request.data.get('ingredients', [])
        use_case = CombineIngredientsUseCase(
            Neo4jIngredientRepository(),
            Neo4jRecipeRepository()
        )
        try:
            result = use_case.execute(ingredient_names)
            serializer = CookingResultSerializer(result)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except ValueError as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

class RecipeListView(APIView):
    def get(self, request):
        repo = Neo4jRecipeRepository()
        recipes = repo.get_all()
        serializer = RecipeSerializer(recipes, many=True)
        return Response(serializer.data)

class SaveRecipeView(APIView):
    def post(self, request, pk):
        # En esta arquitectura simplificada, las recetas ya se guardan al combinar.
        # Podríamos añadir lógica para marcar como "favorito" o similar.
        return Response({"message": "Receta guardada en el libro"}, status=status.HTTP_200_OK)
