from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from apps.core.serializers import IngredientSerializer
from apps.core.neo4j_repositories import Neo4jIngredientRepository

class IngredientListView(APIView):
    def get(self, request):
        repo = Neo4jIngredientRepository()
        ingredients = repo.get_all()
        serializer = IngredientSerializer(ingredients, many=True)
        return Response(serializer.data)

class IngredientDetailView(APIView):
    def get(self, request, pk):
        repo = Neo4jIngredientRepository()
        ingredient = repo.get_by_id(pk)
        if not ingredient:
            return Response(status=status.HTTP_404_NOT_FOUND)
        serializer = IngredientSerializer(ingredient)
        return Response(serializer.data)
