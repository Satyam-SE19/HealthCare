from django.contrib import admin
from .models import TeleconsultationRoom, WebRTCIceCandidate, ConsultationChatMessage

@admin.register(TeleconsultationRoom)
class TeleconsultationRoomAdmin(admin.ModelAdmin):
    list_display = ('room_id', 'appointment', 'jitsi_room_name', 'call_status', 'is_active', 'started_at', 'ended_at')
    list_filter = ('is_active', 'call_status')

@admin.register(WebRTCIceCandidate)
class WebRTCIceCandidateAdmin(admin.ModelAdmin):
    list_display = ('room', 'sender', 'created_at')

@admin.register(ConsultationChatMessage)
class ConsultationChatMessageAdmin(admin.ModelAdmin):
    list_display = ('room', 'sender', 'message', 'sent_at')
