from django.urls import path
from .views import CombineIngredientsView, RecipeListView, SaveRecipeView

urlpatterns = [
    path('combine/', CombineIngredientsView.as_view(), name='combine-ingredients'),
    path('recipes/', RecipeListView.as_view(), name='recipe-list'),
    path('recipes/<str:pk>/save/', SaveRecipeView.as_view(), name='save-recipe'),
]
