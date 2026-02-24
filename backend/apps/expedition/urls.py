from django.urls import path
from .views import PlanExpeditionView

urlpatterns = [
    path('plan/', PlanExpeditionView.as_view(), name='plan-expedition'),
]
