from django.db import models
from accounts.models import User, PatientProfile, DoctorProfile
from appointments.models import Appointment

class Prescription(models.Model):
    patient = models.ForeignKey(PatientProfile, on_delete=models.CASCADE, related_name='prescriptions')
    doctor = models.ForeignKey(DoctorProfile, on_delete=models.CASCADE, related_name='prescriptions_written')
    appointment = models.OneToOneField(Appointment, on_delete=models.SET_NULL, null=True, blank=True, related_name='prescription')
    
    diagnosis = models.CharField(max_length=255, help_text="e.g. Acute Bronchitis, Type-2 Diabetes Mellitus, Iron Deficiency Anemia")
    clinical_notes = models.TextField(blank=True, help_text="Doctor observations, symptoms, physical examination")
    lifestyle_advice = models.TextField(blank=True, help_text="Dietary guidelines, salt reduction, exercises")
    follow_up_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Rx #{self.id} for {self.patient.user.get_full_name()} by {self.doctor.user.get_full_name()} ({self.created_at.strftime('%d-%b-%Y')})"


class PrescriptionItem(models.Model):
    prescription = models.ForeignKey(Prescription, on_delete=models.CASCADE, related_name='items')
    medicine_name = models.CharField(max_length=200, help_text="Prescribed medicine name")
    generic_salt = models.CharField(max_length=200, blank=True, help_text="Affordable generic alternative (Jan Aushadhi)")
    dosage = models.CharField(max_length=100, default='500 mg', help_text="e.g. 500mg, 1 tablet, 5ml")
    frequency = models.CharField(
        max_length=100,
        choices=[
            ('1-0-0', 'Once Daily - Morning (1-0-0)'),
            ('0-0-1', 'Once Daily - Night (0-0-1)'),
            ('1-0-1', 'Twice Daily - Morning & Night (1-0-1)'),
            ('1-1-1', 'Thrice Daily - Morning, Afternoon, Night (1-1-1)'),
            ('SOS', 'As Needed (SOS / आपातकाल)'),
        ],
        default='1-0-1'
    )
    timing = models.CharField(
        max_length=50,
        choices=[
            ('AFTER_FOOD', 'After Meals (भोजन के बाद)'),
            ('BEFORE_FOOD', 'Before Meals / Empty Stomach (खाली पेट)'),
            ('WITH_FOOD', 'With Meals (भोजन के साथ)'),
        ],
        default='AFTER_FOOD'
    )
    duration = models.CharField(max_length=50, default='5 days', help_text="e.g. 3 days, 7 days, 1 month")
    special_instructions = models.CharField(max_length=255, blank=True, help_text="e.g. Drink with warm water")

    def __str__(self):
        return f"{self.medicine_name} ({self.dosage}) - {self.frequency}"


class LabReport(models.Model):
    patient = models.ForeignKey(PatientProfile, on_delete=models.CASCADE, related_name='lab_reports')
    uploaded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    report_title = models.CharField(max_length=200, help_text="e.g. Complete Blood Count (CBC), Fasting Lipid Profile, HbA1c")
    test_date = models.DateField()
    lab_name = models.CharField(max_length=200, default='Government District Hospital Pathology Lab')
    report_file = models.FileField(upload_to='lab_reports/')
    summary = models.TextField(blank=True, help_text="Diagnostic impression or key values")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-test_date']

    def __str__(self):
        return f"{self.report_title} - {self.patient.user.get_full_name()} ({self.test_date})"


class VitalsLog(models.Model):
    patient = models.ForeignKey(PatientProfile, on_delete=models.CASCADE, related_name='vitals')
    recorded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    blood_pressure_systolic = models.PositiveIntegerField(null=True, blank=True, help_text="Systolic (mmHg)")
    blood_pressure_diastolic = models.PositiveIntegerField(null=True, blank=True, help_text="Diastolic (mmHg)")
    fasting_blood_sugar = models.DecimalField(max_digits=5, decimal_places=1, null=True, blank=True, help_text="mg/dL")
    postprandial_blood_sugar = models.DecimalField(max_digits=5, decimal_places=1, null=True, blank=True, help_text="mg/dL")
    hemoglobin = models.DecimalField(max_digits=4, decimal_places=1, null=True, blank=True, help_text="g/dL")
    pulse_rate = models.PositiveIntegerField(null=True, blank=True, help_text="beats/min")
    oxygen_saturation = models.PositiveIntegerField(null=True, blank=True, help_text="SpO2 %")
    body_temperature = models.DecimalField(max_digits=4, decimal_places=1, null=True, blank=True, help_text="°F")
    weight_kg = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    height_cm = models.DecimalField(max_digits=5, decimal_places=1, null=True, blank=True)
    recorded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-recorded_at']

    @property
    def bmi(self):
        if self.weight_kg and self.height_cm and self.height_cm > 0:
            height_m = float(self.height_cm) / 100.0
            return round(float(self.weight_kg) / (height_m * height_m), 1)
        return None

    def __str__(self):
        return f"Vitals for {self.patient.user.get_full_name()} on {self.recorded_at.strftime('%d-%b-%Y')}"
