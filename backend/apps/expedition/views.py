from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from .application.plan_expedition import PlanExpeditionUseCase
from apps.core.neo4j_repositories import Neo4jIngredientRepository, Neo4jRecipeRepository
from apps.core.serializers import RecipeSerializer

class PlanExpeditionView(APIView):
    def post(self, request):
        goal = request.data.get('goal', '')
        available = request.data.get('available_ingredients', [])
        
        use_case = PlanExpeditionUseCase(
            Neo4jIngredientRepository(),
            Neo4jRecipeRepository()
        )
        
        result = use_case.execute(goal, available)
        # Serialize recommended recipes
        result['recommended_recipes'] = RecipeSerializer(result['recommended_recipes'], many=True).data
        
        return Response(result)
