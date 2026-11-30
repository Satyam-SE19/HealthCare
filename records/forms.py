from django import forms
from django.forms import inlineformset_factory
from .models import Prescription, PrescriptionItem, LabReport, VitalsLog

class PrescriptionForm(forms.ModelForm):
    class Meta:
        model = Prescription
        fields = ['diagnosis', 'clinical_notes', 'lifestyle_advice', 'follow_up_date']
        widgets = {
            'diagnosis': forms.TextInput(attrs={'placeholder': 'e.g. Type-2 Diabetes, Essential Hypertension, Viral Bronchitis'}),
            'clinical_notes': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Examination findings, systemic examination...'}),
            'lifestyle_advice': forms.Textarea(attrs={'rows': 2, 'placeholder': 'Diet restrictions, exercise, salt reduction, water intake...'}),
            'follow_up_date': forms.DateInput(attrs={'type': 'date'}),
        }


class PrescriptionItemForm(forms.ModelForm):
    class Meta:
        model = PrescriptionItem
        fields = ['medicine_name', 'generic_salt', 'dosage', 'frequency', 'timing', 'duration', 'special_instructions']
        widgets = {
            'medicine_name': forms.TextInput(attrs={'placeholder': 'Branded medicine name (e.g. Augmentin, Lipitor)'}),
            'generic_salt': forms.TextInput(attrs={'placeholder': 'Jan Aushadhi Generic Salt (e.g. Amoxicillin+Clav, Atorvastatin)'}),
            'dosage': forms.TextInput(attrs={'placeholder': 'e.g. 500mg, 1 tab'}),
            'duration': forms.TextInput(attrs={'placeholder': 'e.g. 5 days, 30 days'}),
            'special_instructions': forms.TextInput(attrs={'placeholder': 'e.g. Take with warm water'}),
        }


PrescriptionItemFormSet = inlineformset_factory(
    Prescription,
    PrescriptionItem,
    form=PrescriptionItemForm,
    extra=2,
    can_delete=True
)


class LabReportUploadForm(forms.ModelForm):
    class Meta:
        model = LabReport
        fields = ['report_title', 'test_date', 'lab_name', 'report_file', 'summary']
        widgets = {
            'report_title': forms.TextInput(attrs={'placeholder': 'e.g. Complete Blood Count (CBC), Lipid Profile, Thyroid Panel'}),
            'test_date': forms.DateInput(attrs={'type': 'date'}),
            'lab_name': forms.TextInput(attrs={'placeholder': 'e.g. District Civil Hospital Pathology Lab'}),
            'summary': forms.Textarea(attrs={'rows': 2, 'placeholder': 'Key readings or impression from the report...'}),
        }


class VitalsLogForm(forms.ModelForm):
    class Meta:
        model = VitalsLog
        fields = [
            'blood_pressure_systolic', 'blood_pressure_diastolic',
            'fasting_blood_sugar', 'postprandial_blood_sugar',
            'hemoglobin', 'pulse_rate', 'oxygen_saturation',
            'body_temperature', 'weight_kg', 'height_cm'
        ]
