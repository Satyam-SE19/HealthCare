from django.contrib import admin
from .models import HealthAssessmentRecord

@admin.register(HealthAssessmentRecord)
class HealthAssessmentRecordAdmin(admin.ModelAdmin):
    list_display = ('id', 'patient', 'assessment_type', 'risk_score', 'risk_level', 'recommended_specialist', 'created_at')
    list_filter = ('assessment_type', 'risk_level')
