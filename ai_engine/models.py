from django.db import models
from accounts.models import PatientProfile

class HealthAssessmentRecord(models.Model):
    ASSESSMENT_TYPES = [
        ('DIABETES', 'Diabetes Mellitus Risk Screening'),
        ('HEART', 'Cardiovascular Heart Disease Risk'),
        ('ANEMIA', 'Anemia & Hemoglobin Risk Detector'),
        ('SYMPTOM_CHECKER', 'Comprehensive Symptom Risk Checker'),
    ]

    RISK_LEVELS = [
        ('LOW', 'Low Risk (कम जोखिम / ਘੱਟ ਖ਼ਤਰਾ)'),
        ('MODERATE', 'Moderate Risk (मध्यम जोखिम / ਦਰਮਿਆਨਾ ਖ਼ਤਰਾ)'),
        ('HIGH', 'High Risk (उच्च जोखिम / ਵੱਧ ਖ਼ਤਰਾ)'),
    ]

    patient = models.ForeignKey(PatientProfile, on_delete=models.CASCADE, null=True, blank=True, related_name='ai_assessments')
    assessment_type = models.CharField(max_length=30, choices=ASSESSMENT_TYPES)
    input_parameters = models.JSONField(default=dict)
    risk_score = models.FloatField(help_text="Calculated risk probability percentage (0 - 100%)")
    risk_level = models.CharField(max_length=20, choices=RISK_LEVELS, default='LOW')
    clinical_recommendation = models.TextField()
    recommended_specialist = models.CharField(max_length=100, default='General Physician')
    top_contributing_factors = models.JSONField(default=list, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        patient_label = self.patient.user.get_full_name() if self.patient else "Anonymous Screening"
        return f"{self.get_assessment_type_display()} - {patient_label}: {self.risk_level} ({self.risk_score:.1f}%)"
