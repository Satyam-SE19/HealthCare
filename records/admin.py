from django.contrib import admin
from .models import Prescription, PrescriptionItem, LabReport, VitalsLog

class PrescriptionItemInline(admin.TabularInline):
    model = PrescriptionItem
    extra = 1

@admin.register(Prescription)
class PrescriptionAdmin(admin.ModelAdmin):
    list_display = ('id', 'patient', 'doctor', 'diagnosis', 'created_at', 'follow_up_date')
    search_fields = ('patient__user__first_name', 'doctor__user__first_name', 'diagnosis')
    inlines = [PrescriptionItemInline]

@admin.register(LabReport)
class LabReportAdmin(admin.ModelAdmin):
    list_display = ('report_title', 'patient', 'test_date', 'lab_name', 'created_at')
    search_fields = ('report_title', 'patient__user__first_name', 'lab_name')

@admin.register(VitalsLog)
class VitalsLogAdmin(admin.ModelAdmin):
    list_display = ('patient', 'blood_pressure_systolic', 'blood_pressure_diastolic', 'fasting_blood_sugar', 'hemoglobin', 'recorded_at')
