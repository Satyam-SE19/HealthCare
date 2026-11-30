from django.urls import path
from . import views

app_name = 'records'

urlpatterns = [
    path('', views.records_index, name='records_index'),
    path('prescription/create/<int:appointment_id>/', views.create_prescription, name='create_prescription'),
    path('prescription/<int:prescription_id>/', views.prescription_detail, name='prescription_detail'),
    path('lab-report/upload/', views.upload_lab_report, name='upload_lab_report'),
    path('vitals/add/', views.add_vitals, name='add_vitals'),
]
