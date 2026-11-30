from django.urls import path
from . import views

app_name = 'locator'

urlpatterns = [
    path('', views.locator_view, name='index'),
]
