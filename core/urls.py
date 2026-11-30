from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('set-language/<str:lang_code>/', views.set_language_view, name='set_language'),
]
