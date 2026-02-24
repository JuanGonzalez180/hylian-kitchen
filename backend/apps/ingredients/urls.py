from django.urls import path
from .views import IngredientListView, IngredientDetailView

urlpatterns = [
    path('', IngredientListView.as_view(), name='ingredient-list'),
    path('<str:pk>/', IngredientDetailView.as_view(), name='ingredient-detail'),
]
