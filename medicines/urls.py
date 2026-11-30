from django.urls import path
from . import views

app_name = 'medicines'

urlpatterns = [
    path('', views.medicine_catalog, name='catalog'),
    path('calculator/', views.savings_calculator, name='calculator'),
    path('pharmacist/', views.pharmacist_portal, name='pharmacist_portal'),
]
