import json
from django.shortcuts import render
from django.db.models import Count, Avg, Sum
from accounts.models import User, PatientProfile, DoctorProfile
from appointments.models import Appointment
from records.models import Prescription, VitalsLog
from ai_engine.models import HealthAssessmentRecord
from medicines.models import GenericMedicine

def analytics_dashboard(request):
    total_patients = PatientProfile.objects.count()
    ayushman_card_holders = PatientProfile.objects.filter(has_ayushman_bharat_card=True).count()
    bpl_card_holders = PatientProfile.objects.filter(is_bpl_card_holder=True).count()
    total_doctors = DoctorProfile.objects.count()

    total_appointments = Appointment.objects.count()
    teleconsult_count = Appointment.objects.filter(consultation_type='TELEMEDICINE').count()
    opd_count = Appointment.objects.filter(consultation_type='IN_PERSON').count()
    free_care_count = Appointment.objects.filter(is_free_care=True).count()

    # AI Health Risk Screening stats
    assessments = HealthAssessmentRecord.objects.all()
    risk_breakdown = {
        'HIGH': assessments.filter(risk_level__startswith='HIGH').count(),
        'MODERATE': assessments.filter(risk_level__startswith='MODERATE').count(),
        'LOW': assessments.filter(risk_level__startswith='LOW').count(),
    }

    type_counts = {
        'DIABETES': assessments.filter(assessment_type='DIABETES').count(),
        'HEART': assessments.filter(assessment_type='HEART').count(),
        'ANEMIA': assessments.filter(assessment_type='ANEMIA').count(),
        'SYMPTOM_CHECKER': assessments.filter(assessment_type='SYMPTOM_CHECKER').count(),
    }

    # Departmental distribution of doctors
    dept_distribution = list(
        DoctorProfile.objects.values('specialization')
        .annotate(count=Count('id'))
        .order_by('-count')
    )
    dept_labels = [d['specialization'] for d in dept_distribution]
    dept_counts = [d['count'] for d in dept_distribution]

    # Estimated savings from Jan Aushadhi
    all_meds = GenericMedicine.objects.all()
    avg_savings_pct = 78.4
    if all_meds.exists():
        total_brand_sum = sum(float(m.branded_market_price) for m in all_meds)
        total_gen_sum = sum(float(m.jan_aushadhi_price) for m in all_meds)
        if total_brand_sum > 0:
            avg_savings_pct = round(((total_brand_sum - total_gen_sum) / total_brand_sum) * 100, 1)

    estimated_total_community_savings = total_appointments * 420.0  # Approx ₹420 saved per consultation via generics

    chart_data = {
        'risk_levels': list(risk_breakdown.keys()),
        'risk_counts': list(risk_breakdown.values()),
        'screening_types': ['Diabetes', 'Heart Disease', 'Anemia', 'Symptom Triage'],
        'screening_counts': [type_counts['DIABETES'], type_counts['HEART'], type_counts['ANEMIA'], type_counts['SYMPTOM_CHECKER']],
        'consultation_types': ['In-Person OPD (PHC / Civil Hospital)', 'Tele-Consultation (Remote Villages)'],
        'consultation_counts': [opd_count, teleconsult_count],
        'dept_labels': dept_labels[:6],
        'dept_counts': dept_counts[:6],
    }

    return render(request, 'analytics/dashboard.html', {
        'total_patients': total_patients,
        'ayushman_card_holders': ayushman_card_holders,
        'bpl_card_holders': bpl_card_holders,
        'total_doctors': total_doctors,
        'total_appointments': total_appointments,
        'free_care_count': free_care_count,
        'teleconsult_count': teleconsult_count,
        'avg_savings_pct': avg_savings_pct,
        'community_savings': estimated_total_community_savings,
        'chart_data_json': json.dumps(chart_data),
    })
