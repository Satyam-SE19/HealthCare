from django.shortcuts import render, redirect
from django.contrib import messages
from .models import HealthAssessmentRecord
from .ml_models import predict_diabetes, predict_heart_disease, predict_anemia, check_symptoms
from accounts.models import PatientProfile

def ai_portal(request):
    recent_assessments = []
    if request.user.is_authenticated and request.user.is_patient:
        recent_assessments = HealthAssessmentRecord.objects.filter(
            patient=request.user.patient_profile
        )[:5]

    return render(request, 'ai_engine/portal.html', {
        'recent_assessments': recent_assessments,
    })


def diabetes_screener(request):
    result = None
    if request.method == 'POST':
        try:
            age = float(request.POST.get('age', 45))
            bmi = float(request.POST.get('bmi', 24.5))
            glucose = float(request.POST.get('glucose', 110))
            bp = float(request.POST.get('bp', 120))
            family_history = int(request.POST.get('family_history', 0))
            activity = int(request.POST.get('activity', 1))
            frequent_urination = int(request.POST.get('frequent_urination', 0))

            result = predict_diabetes(
                age=age,
                bmi=bmi,
                glucose=glucose,
                blood_pressure=bp,
                family_history=family_history,
                physical_activity=activity,
                frequent_urination=frequent_urination
            )

            # Save record if patient is logged in
            if request.user.is_authenticated and request.user.is_patient:
                HealthAssessmentRecord.objects.create(
                    patient=request.user.patient_profile,
                    assessment_type='DIABETES',
                    input_parameters={
                        'age': age, 'bmi': bmi, 'glucose': glucose,
                        'blood_pressure': bp, 'family_history': family_history
                    },
                    risk_score=result['risk_score'],
                    risk_level=result['risk_level'],
                    clinical_recommendation=result['recommendation'],
                    recommended_specialist=result['specialist'],
                    top_contributing_factors=result['contributing_factors']
                )

        except Exception as e:
            messages.error(request, f"Error processing assessment: {str(e)}")

    return render(request, 'ai_engine/diabetes_screener.html', {'result': result})


def heart_screener(request):
    result = None
    if request.method == 'POST':
        try:
            age = float(request.POST.get('age', 50))
            gender = int(request.POST.get('gender', 1))
            chest_pain = int(request.POST.get('chest_pain', 0))
            resting_bp = float(request.POST.get('resting_bp', 125))
            cholesterol = float(request.POST.get('cholesterol', 190))
            fbs = int(request.POST.get('fbs', 0))
            max_hr = float(request.POST.get('max_hr', 140))
            angina = int(request.POST.get('angina', 0))

            result = predict_heart_disease(
                age=age,
                gender=gender,
                chest_pain=chest_pain,
                resting_bp=resting_bp,
                cholesterol=cholesterol,
                fbs_over_120=fbs,
                max_hr=max_hr,
                angina=angina
            )

            if request.user.is_authenticated and request.user.is_patient:
                HealthAssessmentRecord.objects.create(
                    patient=request.user.patient_profile,
                    assessment_type='HEART',
                    input_parameters={
                        'age': age, 'gender': gender, 'chest_pain': chest_pain,
                        'resting_bp': resting_bp, 'cholesterol': cholesterol
                    },
                    risk_score=result['risk_score'],
                    risk_level=result['risk_level'],
                    clinical_recommendation=result['recommendation'],
                    recommended_specialist=result['specialist'],
                    top_contributing_factors=result['contributing_factors']
                )

        except Exception as e:
            messages.error(request, f"Error processing assessment: {str(e)}")

    return render(request, 'ai_engine/heart_screener.html', {'result': result})


def anemia_screener(request):
    result = None
    if request.method == 'POST':
        try:
            hemoglobin = float(request.POST.get('hemoglobin', 12.0))
            gender = int(request.POST.get('gender', 0))
            fatigue = int(request.POST.get('fatigue', 2))
            pallor = int(request.POST.get('pallor', 0))
            breathlessness = int(request.POST.get('breathlessness', 0))
            pregnant = int(request.POST.get('pregnant', 0))

            result = predict_anemia(
                hemoglobin=hemoglobin,
                gender=gender,
                fatigue=fatigue,
                pallor=pallor,
                breathlessness=breathlessness,
                pregnant=pregnant
            )

            if request.user.is_authenticated and request.user.is_patient:
                HealthAssessmentRecord.objects.create(
                    patient=request.user.patient_profile,
                    assessment_type='ANEMIA',
                    input_parameters={
                        'hemoglobin': hemoglobin, 'gender': gender,
                        'fatigue': fatigue, 'pallor': pallor
                    },
                    risk_score=result['risk_score'],
                    risk_level=result['risk_level'],
                    clinical_recommendation=result['recommendation'],
                    recommended_specialist=result['specialist'],
                    top_contributing_factors=result['contributing_factors']
                )

        except Exception as e:
            messages.error(request, f"Error calculating anemia risk: {str(e)}")

    return render(request, 'ai_engine/anemia_screener.html', {'result': result})


def symptom_checker(request):
    result = None
    if request.method == 'POST':
        symptoms = request.POST.getlist('symptoms')
        duration = int(request.POST.get('duration', 2))
        has_fever = request.POST.get('has_fever') == '1'
        severe_pain = request.POST.get('severe_pain') == '1'

        result = check_symptoms(
            symptoms_list=symptoms,
            duration_days=duration,
            has_fever=has_fever,
            severe_pain=severe_pain
        )

        if request.user.is_authenticated and request.user.is_patient:
            HealthAssessmentRecord.objects.create(
                patient=request.user.patient_profile,
                assessment_type='SYMPTOM_CHECKER',
                input_parameters={'symptoms': symptoms, 'duration': duration, 'fever': has_fever},
                risk_score=result['risk_score'],
                risk_level=result['risk_level'],
                clinical_recommendation=result['recommendation'],
                recommended_specialist=result['specialist'],
                top_contributing_factors=[f"Symptoms reported: {', '.join(symptoms)}"]
            )

    return render(request, 'ai_engine/symptom_checker.html', {'result': result})
