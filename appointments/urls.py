from django.urls import path
from . import views

app_name = 'appointments'

urlpatterns = [
    path('book/', views.book_appointment, name='book_appointment'),
    path('my-appointments/', views.my_appointments, name='my_appointments'),
    path('token/<str:token_number>/', views.appointment_detail, name='appointment_detail'),
    path('doctor/queue/', views.doctor_queue, name='doctor_queue'),
    path('doctor/update-status/<str:token_number>/<str:new_status>/', views.update_appointment_status, name='update_status'),
    path('cancel/<str:token_number>/', views.cancel_appointment, name='cancel_appointment'),
]
