import uuid
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import User, PatientProfile, DoctorProfile
from .forms import PatientRegistrationForm, DoctorRegistrationForm, PatientProfileUpdateForm

def login_view(request):
    if request.user.is_authenticated:
        return redirect('core:dashboard')

    portal = request.GET.get('portal', 'patient')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        selected_portal = request.POST.get('portal', portal)
        remember_me = request.POST.get('remember_me')

        if form.is_valid():
            user = form.get_user()

            # Verify role alignment if specific portal was chosen
            if selected_portal == 'doctor' and not (user.is_doctor or user.is_staff):
                messages.warning(request, "This account is registered as a Patient. Redirecting you to your Patient Health Portal.")
            elif selected_portal == 'admin' and not (user.is_health_admin or user.is_staff):
                messages.error(request, "Access restricted. You must have Health Administrator credentials to access the Directorate portal.")
                return render(request, 'accounts/login.html', {'form': form, 'portal': selected_portal})

            login(request, user)

            if remember_me:
                request.session.set_expiry(1209600)  # 2 weeks
            else:
                request.session.set_expiry(0)  # On browser close

            messages.success(request, f"Welcome back, {user.get_full_name() or user.username}!")
            return redirect('core:dashboard')
        else:
            messages.error(request, "Invalid username or password. Please check your credentials and try again.")
            portal = selected_portal
    else:
        form = AuthenticationForm()

    return render(request, 'accounts/login.html', {'form': form, 'portal': portal})



def register_patient(request):
    if request.user.is_authenticated:
        return redirect('core:dashboard')

    if request.method == 'POST':
        form = PatientRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Your Swasthya Setu digital health account and Emergency Health QR card have been created!")
            return redirect('core:dashboard')
    else:
        form = PatientRegistrationForm()

    return render(request, 'accounts/register_patient.html', {'form': form})


def register_doctor(request):
    if request.user.is_authenticated:
        return redirect('core:dashboard')

    if request.method == 'POST':
        form = DoctorRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Doctor account created! Welcome to Swasthya Setu Provider Network.")
            return redirect('appointments:doctor_queue')
    else:
        form = DoctorRegistrationForm()

    return render(request, 'accounts/register_doctor.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out successfully.")
    return redirect('core:home')


@login_required
def profile_view(request):
    user = request.user
    if user.is_patient:
        profile = user.patient_profile
        if request.method == 'POST':
            form = PatientProfileUpdateForm(request.POST, instance=profile)
            if form.is_valid():
                form.save()
                profile.generate_emergency_qr(request.build_absolute_uri('/')[:-1])
                profile.save()
                messages.success(request, "Medical profile and Emergency QR card updated!")
                return redirect('accounts:profile')
        else:
            form = PatientProfileUpdateForm(instance=profile)
        return render(request, 'accounts/patient_profile.html', {'form': form, 'profile': profile})
    elif user.is_doctor:
        profile = user.doctor_profile
        return render(request, 'accounts/doctor_profile.html', {'profile': profile})
    else:
        return render(request, 'accounts/generic_profile.html', {'user': user})


def emergency_card_view(request, patient_uuid):
    """
    Publicly accessible Emergency Lifesaver endpoint.
    Scanned via QR Code on patient wristband, physical card, or phone lockscreen.
    Displays non-sensitive, critical emergency parameters:
    - Blood Group
    - Severe Allergies
    - Chronic Conditions
    - Emergency Contacts (1-touch call)
    - Ayushman / BPL eligibility status
    """
    patient = get_object_or_404(PatientProfile, uuid=patient_uuid)
    return render(request, 'accounts/emergency_card.html', {
        'patient': patient,
        'user_obj': patient.user,
    })


@login_required
def print_health_card(request):
    if not request.user.is_patient:
        messages.error(request, "Health Card is available for patient accounts.")
        return redirect('core:dashboard')

    profile = request.user.patient_profile
    if not profile.qr_code:
        profile.generate_emergency_qr(request.build_absolute_uri('/')[:-1])
        profile.save()

    return render(request, 'accounts/print_health_card.html', {
        'profile': profile,
    })
