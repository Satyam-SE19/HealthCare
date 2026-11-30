from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Appointment, DoctorSlot
from .forms import BookAppointmentForm, DoctorSlotForm
from accounts.models import DoctorProfile, PatientProfile
from telemedicine.models import TeleconsultationRoom

@login_required
def book_appointment(request):
    if not request.user.is_patient:
        messages.warning(request, "Only registered patients can book appointments.")
        return redirect('core:dashboard')

    patient = request.user.patient_profile
    preselected_doc_id = request.GET.get('doctor_id')
    initial_data = {}
    if preselected_doc_id:
        try:
            initial_data['doctor'] = DoctorProfile.objects.get(id=preselected_doc_id)
        except DoctorProfile.DoesNotExist:
            pass

    if request.method == 'POST':
        form = BookAppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.patient = patient
            appointment.save()

            # If teleconsultation, automatically provision secure video room
            if appointment.consultation_type == 'TELEMEDICINE':
                TeleconsultationRoom.objects.get_or_create(
                    appointment=appointment,
                    defaults={'is_active': True}
                )

            messages.success(
                request,
                f"Appointment booked! Your OPD Token is {appointment.token_number}. Position in line: #{appointment.queue_position}."
            )
            return redirect('appointments:appointment_detail', token_number=appointment.token_number)
    else:
        form = BookAppointmentForm(initial=initial_data)

    doctors = DoctorProfile.objects.filter(user__is_active=True, user__role='DOCTOR').select_related('user')
    return render(request, 'appointments/book_appointment.html', {
        'form': form,
        'doctors': doctors,
        'patient': patient,
    })


@login_required
def my_appointments(request):
    if not request.user.is_patient:
        return redirect('core:dashboard')

    patient = request.user.patient_profile
    appointments = Appointment.objects.filter(patient=patient).order_by('-appointment_date', '-created_at')

    return render(request, 'appointments/my_appointments.html', {
        'appointments': appointments,
        'patient': patient,
    })


@login_required
def appointment_detail(request, token_number):
    appointment = get_object_or_404(Appointment, token_number=token_number)

    # Queue tracker calculations
    today = timezone.now().date()
    if appointment.appointment_date == today and appointment.status in ['CONFIRMED', 'PENDING']:
        ahead_count = Appointment.objects.filter(
            doctor=appointment.doctor,
            appointment_date=today,
            status='CONFIRMED',
            queue_position__lt=appointment.queue_position
        ).count()
        current_consulting = Appointment.objects.filter(
            doctor=appointment.doctor,
            appointment_date=today,
            status='IN_PROGRESS'
        ).first()
    else:
        ahead_count = max(0, appointment.queue_position - 1)
        current_consulting = None

    return render(request, 'appointments/appointment_detail.html', {
        'appointment': appointment,
        'ahead_count': ahead_count,
        'current_consulting': current_consulting,
    })


@login_required
def doctor_queue(request):
    if not request.user.is_doctor:
        messages.error(request, "Access restricted to medical doctors.")
        return redirect('core:dashboard')

    doctor = request.user.doctor_profile
    selected_date_str = request.GET.get('date')
    if selected_date_str:
        try:
            target_date = timezone.datetime.strptime(selected_date_str, '%Y-%m-%d').date()
        except ValueError:
            target_date = timezone.now().date()
    else:
        target_date = timezone.now().date()

    appointments = Appointment.objects.filter(
        doctor=doctor,
        appointment_date=target_date
    ).select_related('patient', 'patient__user').order_by('queue_position')

    in_progress = appointments.filter(status='IN_PROGRESS').first()
    waiting_queue = appointments.filter(status='CONFIRMED')
    completed_today = appointments.filter(status='COMPLETED')

    return render(request, 'appointments/doctor_queue.html', {
        'doctor': doctor,
        'target_date': target_date,
        'appointments': appointments,
        'in_progress': in_progress,
        'waiting_queue': waiting_queue,
        'completed_today': completed_today,
    })


@login_required
def update_appointment_status(request, token_number, new_status):
    if not request.user.is_doctor:
        messages.error(request, "Permission denied.")
        return redirect('core:dashboard')

    doctor = request.user.doctor_profile
    appointment = get_object_or_404(Appointment, token_number=token_number, doctor=doctor)

    if new_status in ['IN_PROGRESS', 'COMPLETED', 'CANCELLED', 'CONFIRMED']:
        # If moving to IN_PROGRESS, any existing in-progress can be set to confirmed or completed
        if new_status == 'IN_PROGRESS':
            Appointment.objects.filter(
                doctor=doctor,
                appointment_date=appointment.appointment_date,
                status='IN_PROGRESS'
            ).update(status='CONFIRMED')

        appointment.status = new_status
        appointment.save()
        messages.success(request, f"Token #{token_number} status changed to {appointment.get_status_display()}.")

    return redirect('appointments:doctor_queue')


@login_required
def cancel_appointment(request, token_number):
    appointment = get_object_or_404(Appointment, token_number=token_number)
    if request.user.is_patient and appointment.patient.user == request.user:
        appointment.status = 'CANCELLED'
        appointment.save()
        messages.info(request, f"Appointment #{token_number} has been cancelled.")
        return redirect('appointments:my_appointments')
    elif request.user.is_doctor and appointment.doctor.user == request.user:
        appointment.status = 'CANCELLED'
        appointment.save()
        messages.info(request, f"Appointment #{token_number} has been cancelled.")
        return redirect('appointments:doctor_queue')
    return redirect('core:dashboard')
