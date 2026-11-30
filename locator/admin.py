from django.contrib import admin
from .models import HealthcareCenter

@admin.register(HealthcareCenter)
class HealthcareCenterAdmin(admin.ModelAdmin):
    list_display = ('name', 'center_type', 'district', 'state', 'contact_number', 'is_free_care_available', 'ayushman_bharat_empanelled')
    list_filter = ('center_type', 'district', 'is_free_care_available', 'ayushman_bharat_empanelled')
    search_fields = ('name', 'address', 'district')
