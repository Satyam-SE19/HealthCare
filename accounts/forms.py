from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, PatientProfile, DoctorProfile, PharmacistProfile

class PatientRegistrationForm(UserCreationForm):
    first_name = forms.CharField(max_length=50, required=True, label="Full Name / ਪੂਰਾ ਨਾਮ / पूरा नाम")
    phone_number = forms.CharField(max_length=15, required=True, label="Mobile Number (फॉर SMS / ਫ਼ੋਨ ਨੰਬਰ)")
    abha_id = forms.CharField(max_length=20, required=False, label="ABHA / Health ID (Optional)")
    gender = forms.ChoiceField(choices=PatientProfile.GENDER_CHOICES, required=True, label="Gender")
    date_of_birth = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}), required=False, label="Date of Birth")
    blood_group = forms.ChoiceField(choices=PatientProfile.BLOOD_GROUPS, required=False, label="Blood Group")
    allergies = forms.CharField(widget=forms.TextInput(attrs={'placeholder': 'e.g. Penicillin, Peanuts'}), required=False, label="Known Drug/Food Allergies")
    emergency_contact_name = forms.CharField(max_length=100, required=True, label="Emergency Contact Name")
    emergency_contact_phone = forms.CharField(max_length=15, required=True, label="Emergency Contact Phone")
    emergency_contact_relation = forms.CharField(max_length=50, required=True, label="Relationship (e.g. Spouse, Father)")
    village_or_city = forms.CharField(max_length=100, required=True, label="Village / Town / City")
    district = forms.CharField(max_length=100, required=True, label="District")
    state = forms.CharField(max_length=100, initial='Punjab', label="State")
    has_ayushman_bharat_card = forms.BooleanField(required=False, label="Ayushman Bharat / PM-JAY Card Holder (Free Care)")
    is_bpl_card_holder = forms.BooleanField(required=False, label="Below Poverty Line (BPL) Yellow Card Holder")

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'first_name', 'phone_number', 'email')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = 'PATIENT'
        if commit:
            user.save()
            profile = PatientProfile.objects.create(
                user=user,
                abha_id=self.cleaned_data.get('abha_id') or None,
                gender=self.cleaned_data.get('gender'),
                date_of_birth=self.cleaned_data.get('date_of_birth'),
                blood_group=self.cleaned_data.get('blood_group'),
                allergies=self.cleaned_data.get('allergies'),
                emergency_contact_name=self.cleaned_data.get('emergency_contact_name'),
                emergency_contact_phone=self.cleaned_data.get('emergency_contact_phone'),
                emergency_contact_relation=self.cleaned_data.get('emergency_contact_relation'),
                village_or_city=self.cleaned_data.get('village_or_city'),
                district=self.cleaned_data.get('district'),
                state=self.cleaned_data.get('state'),
                has_ayushman_bharat_card=self.cleaned_data.get('has_ayushman_bharat_card'),
                is_bpl_card_holder=self.cleaned_data.get('is_bpl_card_holder'),
            )
            profile.generate_emergency_qr()
            profile.save()
        return user


class DoctorRegistrationForm(UserCreationForm):
    first_name = forms.CharField(max_length=50, required=True, label="Doctor Full Name (e.g. Dr. Rajesh Sharma)")
    phone_number = forms.CharField(max_length=15, required=True)
    medical_registration_number = forms.CharField(max_length=50, required=True, label="State Medical Council / NMC Reg No.")
    specialization = forms.ChoiceField(choices=DoctorProfile.SPECIALIZATION_CHOICES, required=True)
    qualification = forms.CharField(max_length=100, initial='MBBS, MD', required=True)
    hospital_name = forms.CharField(max_length=200, required=True, label="Hospital, PHC, or CHC Name")
    is_govt_doctor = forms.BooleanField(required=False, initial=True, label="Government Doctor / PHC Incharge")
    consultation_fee = forms.DecimalField(max_digits=8, decimal_places=2, initial=0.00, label="Consultation Fee (₹0 for Govt Free Care)")
    experience_years = forms.IntegerField(initial=5, required=True)
    languages_spoken = forms.CharField(max_length=150, initial='Hindi, Punjabi, English')
    is_available_for_teleconsult = forms.BooleanField(required=False, initial=True, label="Available for Rural Tele-Consultation")

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'first_name', 'phone_number', 'email')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = 'DOCTOR'
        if commit:
            user.save()
            DoctorProfile.objects.create(
                user=user,
                medical_registration_number=self.cleaned_data.get('medical_registration_number'),
                specialization=self.cleaned_data.get('specialization'),
                qualification=self.cleaned_data.get('qualification'),
                hospital_name=self.cleaned_data.get('hospital_name'),
                is_govt_doctor=self.cleaned_data.get('is_govt_doctor'),
                consultation_fee=self.cleaned_data.get('consultation_fee'),
                experience_years=self.cleaned_data.get('experience_years'),
                languages_spoken=self.cleaned_data.get('languages_spoken'),
                is_available_for_teleconsult=self.cleaned_data.get('is_available_for_teleconsult'),
            )
        return user


class PatientProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = PatientProfile
        fields = [
            'blood_group', 'allergies', 'chronic_conditions', 'ongoing_medications',
            'emergency_contact_name', 'emergency_contact_phone', 'emergency_contact_relation',
            'address', 'village_or_city', 'district', 'state', 'pincode',
            'has_ayushman_bharat_card', 'ayushman_card_number', 'is_bpl_card_holder'
        ]
        widgets = {
            'allergies': forms.Textarea(attrs={'rows': 2}),
            'chronic_conditions': forms.Textarea(attrs={'rows': 2}),
            'ongoing_medications': forms.Textarea(attrs={'rows': 2}),
            'address': forms.Textarea(attrs={'rows': 2}),
        }
