from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Prescription, PrescriptionItem, LabReport, VitalsLog
from .forms import PrescriptionForm, PrescriptionItemFormSet, LabReportUploadForm, VitalsLogForm
from accounts.models import PatientProfile, DoctorProfile
from appointments.models import Appointment

@login_required
def records_index(request):
    if request.user.is_patient:
        patient = request.user.patient_profile
    elif request.user.is_doctor:
        # Check if patient_id was passed
        patient_id = request.GET.get('patient_id')
        if patient_id:
            patient = get_object_or_404(PatientProfile, id=patient_id)
        else:
            messages.info(request, "Select a patient from your appointment queue to view their medical history.")
            return redirect('appointments:doctor_queue')
    else:
        return redirect('core:dashboard')

    prescriptions = Prescription.objects.filter(patient=patient).prefetch_related('items')
    lab_reports = LabReport.objects.filter(patient=patient)
    vitals_history = VitalsLog.objects.filter(patient=patient)
    latest_vitals = vitals_history.first()

    return render(request, 'records/ehr_dashboard.html', {
        'patient': patient,
        'prescriptions': prescriptions,
        'lab_reports': lab_reports,
        'vitals_history': vitals_history,
        'latest_vitals': latest_vitals,
        'is_doctor_view': request.user.is_doctor,
    })


@login_required
def create_prescription(request, appointment_id):
    if not request.user.is_doctor:
        messages.error(request, "Only certified doctors can write prescriptions.")
        return redirect('core:dashboard')

    doctor = request.user.doctor_profile
    appointment = get_object_or_404(Appointment, id=appointment_id, doctor=doctor)
    patient = appointment.patient

    # Check if a prescription already exists for this appointment
    if hasattr(appointment, 'prescription') and appointment.prescription:
        return redirect('records:prescription_detail', prescription_id=appointment.prescription.id)

    if request.method == 'POST':
        form = PrescriptionForm(request.POST)
        formset = PrescriptionItemFormSet(request.POST)
        if form.is_valid() and formset.is_valid():
            prescription = form.save(commit=False)
            prescription.doctor = doctor
            prescription.patient = patient
            prescription.appointment = appointment
            prescription.save()

            formset.instance = prescription
            formset.save()

            # Mark appointment as COMPLETED
            appointment.status = 'COMPLETED'
            appointment.save()

            messages.success(request, f"Digital Prescription issued for {patient.user.get_full_name()}!")
            return redirect('records:prescription_detail', prescription_id=prescription.id)
    else:
        form = PrescriptionForm()
        formset = PrescriptionItemFormSet()

    return render(request, 'records/create_prescription.html', {
        'form': form,
        'formset': formset,
        'appointment': appointment,
        'patient': patient,
        'doctor': doctor,
    })


@login_required
def prescription_detail(request, prescription_id):
    prescription = get_object_or_404(
        Prescription.objects.select_related('patient', 'doctor', 'doctor__user', 'patient__user'),
        id=prescription_id
    )
    # Check access permission
    if request.user.is_patient and prescription.patient.user != request.user:
        messages.error(request, "Permission denied.")
        return redirect('core:dashboard')

    items = prescription.items.all()
    return render(request, 'records/prescription_detail.html', {
        'prescription': prescription,
        'items': items,
        'patient': prescription.patient,
        'doctor': prescription.doctor,
    })


@login_required
def upload_lab_report(request):
    if request.user.is_patient:
        patient = request.user.patient_profile
    elif request.user.is_doctor:
        patient_id = request.GET.get('patient_id')
        if not patient_id:
            messages.error(request, "Please specify a patient.")
            return redirect('appointments:doctor_queue')
        patient = get_object_or_404(PatientProfile, id=patient_id)
    else:
        return redirect('core:dashboard')

    if request.method == 'POST':
        form = LabReportUploadForm(request.POST, request.FILES)
        if form.is_valid():
            lab_report = form.save(commit=False)
            lab_report.patient = patient
            lab_report.uploaded_by = request.user
            lab_report.save()
            messages.success(request, f"Lab report '{lab_report.report_title}' uploaded to health records!")
            return redirect('records:records_index')
    else:
        form = LabReportUploadForm()

    return render(request, 'records/upload_lab_report.html', {
        'form': form,
        'patient': patient,
    })


@login_required
def add_vitals(request):
    if request.user.is_patient:
        patient = request.user.patient_profile
    elif request.user.is_doctor:
        patient_id = request.GET.get('patient_id')
        if not patient_id:
            return redirect('appointments:doctor_queue')
        patient = get_object_or_404(PatientProfile, id=patient_id)
    else:
        return redirect('core:dashboard')

    if request.method == 'POST':
        form = VitalsLogForm(request.POST)
        if form.is_valid():
            vitals = form.save(commit=False)
            vitals.patient = patient
            vitals.recorded_by = request.user
            vitals.save()
            messages.success(request, "Vitals recorded successfully!")
            return redirect('records:records_index')
    else:
        form = VitalsLogForm()

    return render(request, 'records/add_vitals.html', {
        'form': form,
        'patient': patient,
    })
