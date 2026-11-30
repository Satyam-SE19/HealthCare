from django.contrib import admin
from .models import DoctorSlot, Appointment

@admin.register(DoctorSlot)
class DoctorSlotAdmin(admin.ModelAdmin):
    list_display = ('doctor', 'date', 'start_time', 'end_time', 'slot_type', 'booked_count', 'max_patients', 'is_active')
    list_filter = ('slot_type', 'date', 'is_active')

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('token_number', 'patient', 'doctor', 'appointment_date', 'consultation_type', 'status', 'queue_position', 'is_free_care')
    list_filter = ('status', 'consultation_type', 'is_free_care', 'appointment_date')
    search_fields = ('token_number', 'patient__user__first_name', 'patient__user__last_name', 'doctor__user__first_name')
