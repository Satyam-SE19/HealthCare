from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.utils import translation
from django.utils import timezone
from accounts.models import DoctorProfile, PatientProfile
from appointments.models import Appointment
from records.models import Prescription, VitalsLog
from medicines.models import GenericMedicine

def home(request):
    featured_doctors = DoctorProfile.objects.filter(
        user__is_active=True, 
        user__role='DOCTOR'
    ).select_related('user')[:4]
    
    popular_medicines = GenericMedicine.objects.all()[:6]
    
    stats = {
        'total_doctors': DoctorProfile.objects.filter(user__is_active=True, user__role='DOCTOR').count(),
        'total_patients': PatientProfile.objects.filter(user__is_active=True, user__role='PATIENT').count(),
        'generic_medicines': GenericMedicine.objects.count(),
        'teleconsultations': Appointment.objects.filter(consultation_type='TELEMEDICINE').count(),
    }

    active_user_appointment = None
    if request.user.is_authenticated and request.user.is_patient:
        try:
            active_user_appointment = Appointment.objects.filter(
                patient=request.user.patient_profile,
                status__in=['CONFIRMED', 'IN_PROGRESS', 'PENDING']
            ).order_by('appointment_date', 'queue_position').first()
        except PatientProfile.DoesNotExist:
            pass

    return render(request, 'core/home.html', {
        'featured_doctors': featured_doctors,
        'popular_medicines': popular_medicines,
        'stats': stats,
        'active_user_appointment': active_user_appointment,
    })


@login_required
def dashboard(request):
    user = request.user
    if user.is_health_admin:
        return redirect('analytics:dashboard')
    elif user.is_doctor:
        return redirect('appointments:doctor_queue')
    elif user.is_pharmacist:
        return redirect('medicines:pharmacist_portal')
    else:
        # Patient Dashboard
        try:
            profile = user.patient_profile
        except PatientProfile.DoesNotExist:
            profile = PatientProfile.objects.create(user=user)
            profile.generate_emergency_qr()
            profile.save()

        upcoming_appointments = Appointment.objects.filter(
            patient=profile,
            status__in=['CONFIRMED', 'PENDING', 'IN_PROGRESS']
        ).order_by('appointment_date', 'queue_position')

        recent_prescriptions = Prescription.objects.filter(patient=profile).order_by('-created_at')[:3]
        recent_vitals = VitalsLog.objects.filter(patient=profile).order_by('-recorded_at').first()

        return render(request, 'core/patient_dashboard.html', {
            'profile': profile,
            'upcoming_appointments': upcoming_appointments,
            'recent_prescriptions': recent_prescriptions,
            'recent_vitals': recent_vitals,
        })


def set_language_view(request, lang_code):
    if lang_code in ['en', 'hi', 'pa']:
        translation.activate(lang_code)
        response = redirect(request.META.get('HTTP_REFERER', '/'))
        response.set_cookie('django_language', lang_code, max_age=365*24*60*60)
        request.session['django_language'] = lang_code
        return response
    return redirect('/')
