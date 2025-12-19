from django.urls import path
from .views import AIHealthInsightView

urlpatterns = [
     path("health-insights/",AIHealthInsightView.as_view()),

     
]
