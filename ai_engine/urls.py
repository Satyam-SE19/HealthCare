from django.urls import path
from . import views

app_name = 'ai_engine'

urlpatterns = [
    path('', views.ai_portal, name='portal'),
    path('diabetes/', views.diabetes_screener, name='diabetes'),
    path('heart/', views.heart_screener, name='heart'),
    path('anemia/', views.anemia_screener, name='anemia'),
    path('symptom-checker/', views.symptom_checker, name='symptom_checker'),
]
