from django.urls import path
from . import views

app_name = 'telemedicine'

urlpatterns = [
    path('', views.telemedicine_lobby, name='lobby'),
    path('instant/<int:doctor_id>/', views.start_instant_call, name='start_instant_call'),
    path('start/<int:appointment_id>/', views.start_instant_call_appointment, name='start_instant_call_appointment'),
    path('room/<uuid:room_id>/', views.join_consultation, name='join_consultation'),
    path('room/<uuid:room_id>/signal/', views.webrtc_signal_api, name='webrtc_signal_api'),
    path('room/<uuid:room_id>/send/', views.send_chat_message, name='send_chat_message'),
    path('room/<uuid:room_id>/messages-api/', views.get_chat_messages_api, name='get_chat_messages_api'),
    path('room/<uuid:room_id>/end/', views.end_consultation, name='end_consultation'),
]
