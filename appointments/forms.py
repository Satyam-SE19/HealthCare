from django import forms
from django.utils import timezone
from .models import Appointment, DoctorSlot
from accounts.models import DoctorProfile

class BookAppointmentForm(forms.ModelForm):
    doctor = forms.ModelChoiceField(
        queryset=DoctorProfile.objects.filter(user__is_active=True, user__role='DOCTOR').select_related('user'),
        required=True,
        label="Select Doctor / Specialist (चिकित्सक चुनें / ਡਾਕਟਰ ਚੁਣੋ)"
    )
    appointment_date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'}),
        required=True,
        initial=timezone.now().date,
        label="Appointment Date (तारीख / ਮਿਤੀ)"
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Ensure only genuinely registered and active medical doctors appear in dropdown
        self.fields['doctor'].queryset = DoctorProfile.objects.filter(
            user__is_active=True, 
            user__role='DOCTOR'
        ).select_related('user')

    class Meta:
        model = Appointment
        fields = ['doctor', 'appointment_date', 'consultation_type', 'symptoms']
        widgets = {
            'symptoms': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'Describe current symptoms (e.g. Fever for 3 days, cough, joint pain, chest tightness)...'
            }),
        }


class DoctorSlotForm(forms.ModelForm):
    class Meta:
        model = DoctorSlot
        fields = ['date', 'start_time', 'end_time', 'slot_type', 'max_patients']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'start_time': forms.TimeInput(attrs={'type': 'time'}),
            'end_time': forms.TimeInput(attrs={'type': 'time'}),
        }
