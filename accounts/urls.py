from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/patient/', views.register_patient, name='register_patient'),
    path('register/doctor/', views.register_doctor, name='register_doctor'),
    path('profile/', views.profile_view, name='profile'),
    path('emergency/<uuid:patient_uuid>/', views.emergency_card_view, name='emergency_card'),
    path('health-card/print/', views.print_health_card, name='print_health_card'),
]
