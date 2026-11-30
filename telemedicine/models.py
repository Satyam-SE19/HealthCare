import uuid
from django.db import models
from accounts.models import User
from appointments.models import Appointment

class TeleconsultationRoom(models.Model):
    CALL_STATUS_CHOICES = [
        ('WAITING', 'Waiting for Peer to Join'),
        ('RINGING', 'Calling...'),
        ('CONNECTED', 'Connected in Call'),
        ('ENDED', 'Call Ended'),
    ]

    appointment = models.OneToOneField(Appointment, on_delete=models.CASCADE, related_name='teleconsult_room')
    room_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    jitsi_room_name = models.CharField(max_length=150, unique=True)
    is_active = models.BooleanField(default=True)
    call_status = models.CharField(max_length=20, choices=CALL_STATUS_CHOICES, default='WAITING')
    
    # WebRTC Signaling State
    sdp_offer = models.TextField(blank=True, null=True)
    offer_sender = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='sent_offers')
    sdp_answer = models.TextField(blank=True, null=True)
    answer_sender = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='sent_answers')

    created_at = models.DateTimeField(auto_now_add=True)
    started_at = models.DateTimeField(null=True, blank=True)
    ended_at = models.DateTimeField(null=True, blank=True)
    doctor_clinical_notes = models.TextField(blank=True)

    def save(self, *args, **kwargs):
        if not self.jitsi_room_name:
            self.jitsi_room_name = f"SwasthyaSetu-WebRTC-{self.appointment.token_number}-{uuid.uuid4().hex[:8]}"
        super().save(*args, **kwargs)

    @property
    def room_name(self):
        return self.jitsi_room_name

    def __str__(self):
        return f"WebRTC Room: {self.appointment.token_number} ({self.appointment.patient.user.get_full_name()} & Dr. {self.appointment.doctor.user.get_full_name()})"


class WebRTCIceCandidate(models.Model):
    room = models.ForeignKey(TeleconsultationRoom, on_delete=models.CASCADE, related_name='ice_candidates')
    sender = models.ForeignKey(User, on_delete=models.CASCADE)
    candidate_data = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f"ICE Candidate from {self.sender.username} in Room {self.room.id}"


class ConsultationChatMessage(models.Model):
    room = models.ForeignKey(TeleconsultationRoom, on_delete=models.CASCADE, related_name='chat_messages')
    sender = models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.TextField()
    attachment = models.FileField(upload_to='telemedicine_attachments/', null=True, blank=True)
    sent_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['sent_at']

    def __str__(self):
        return f"[{self.sent_at.strftime('%H:%M')}] {self.sender.username}: {self.message[:30]}"
