from django.urls import path, include

urlpatterns = [
    path('api/ingredients/', include('apps.ingredients.urls')),
    path('api/', include('apps.recipes.urls')),
    path('api/expedition/', include('apps.expedition.urls')),
]
