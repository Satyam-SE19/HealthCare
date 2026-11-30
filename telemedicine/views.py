import json
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib import messages
from django.utils import timezone
from .models import TeleconsultationRoom, WebRTCIceCandidate, ConsultationChatMessage
from appointments.models import Appointment
from accounts.models import DoctorProfile, PatientProfile


def telemedicine_lobby(request):
    """
    Central WebRTC Tele-Consultation Hub.
    Allows patients and doctors to view active sessions, conduct hardware checks,
    and start instant peer-to-peer WebRTC video consultations with registered doctors.
    """
    user = request.user
    active_rooms = []
    queued_appointments = []
    user_doctor_profile = None
    user_patient_profile = None

    # Filter strictly for active, registered doctors
    registered_doctors = DoctorProfile.objects.filter(
        user__is_active=True, 
        user__role='DOCTOR'
    ).select_related('user').order_by('user__first_name')

    if user.is_authenticated:
        if user.is_doctor:
            try:
                user_doctor_profile = user.doctor_profile
                active_rooms = TeleconsultationRoom.objects.filter(
                    appointment__doctor=user_doctor_profile,
                    is_active=True
                ).select_related('appointment', 'appointment__patient', 'appointment__patient__user').order_by('-created_at')

                queued_appointments = Appointment.objects.filter(
                    doctor=user_doctor_profile,
                    consultation_type='TELEMEDICINE',
                    status__in=['CONFIRMED', 'PENDING', 'IN_PROGRESS'],
                    appointment_date=timezone.now().date()
                ).select_related('patient', 'patient__user').order_by('queue_position')
            except DoctorProfile.DoesNotExist:
                pass

        elif user.is_patient:
            try:
                user_patient_profile = user.patient_profile
                active_rooms = TeleconsultationRoom.objects.filter(
                    appointment__patient=user_patient_profile,
                    is_active=True
                ).select_related('appointment', 'appointment__doctor', 'appointment__doctor__user').order_by('-created_at')

                queued_appointments = Appointment.objects.filter(
                    patient=user_patient_profile,
                    consultation_type='TELEMEDICINE',
                    status__in=['CONFIRMED', 'PENDING', 'IN_PROGRESS']
                ).select_related('doctor', 'doctor__user').order_by('appointment_date', 'queue_position')
            except PatientProfile.DoesNotExist:
                pass

    return render(request, 'telemedicine/lobby.html', {
        'registered_doctors': registered_doctors,
        'active_rooms': active_rooms,
        'queued_appointments': queued_appointments,
        'user_doctor_profile': user_doctor_profile,
        'user_patient_profile': user_patient_profile,
    })


@login_required
def start_instant_call(request, doctor_id):
    """
    Initiate or join an instant WebRTC Video Call with a registered doctor.
    Automatically creates an active teleconsultation appointment and chamber room.
    """
    if not request.user.is_patient:
        messages.warning(request, "Only registered patients can initiate an instant doctor video call.")
        return redirect('telemedicine:lobby')

    doctor = get_object_or_404(DoctorProfile, id=doctor_id, user__is_active=True, user__role='DOCTOR')
    patient = request.user.patient_profile
    today = timezone.now().date()

    # Check if an existing open teleconsultation appointment exists for today
    appointment = Appointment.objects.filter(
        patient=patient,
        doctor=doctor,
        appointment_date=today,
        consultation_type='TELEMEDICINE',
        status__in=['CONFIRMED', 'IN_PROGRESS', 'PENDING']
    ).first()

    if not appointment:
        appointment = Appointment.objects.create(
            patient=patient,
            doctor=doctor,
            appointment_date=today,
            consultation_type='TELEMEDICINE',
            symptoms='Instant WebRTC Tele-Consultation Request',
            status='IN_PROGRESS',
        )

    # Provision WebRTC Chamber Room
    room, _ = TeleconsultationRoom.objects.get_or_create(
        appointment=appointment,
        defaults={'is_active': True, 'call_status': 'WAITING'}
    )
    room.is_active = True
    room.save()

    messages.success(request, f"Connected to Dr. {doctor.user.get_full_name()}'s WebRTC Chamber.")
    return redirect('telemedicine:join_consultation', room_id=room.room_id)


@login_required
def start_instant_call_appointment(request, appointment_id):
    """
    Start WebRTC video room directly from an existing appointment (e.g. from doctor queue).
    """
    appointment = get_object_or_404(Appointment, id=appointment_id)
    user = request.user

    # Authorization check
    if user != appointment.doctor.user and user != appointment.patient.user and not user.is_staff:
        messages.error(request, "Unauthorized to start this consultation.")
        return redirect('telemedicine:lobby')

    if appointment.consultation_type != 'TELEMEDICINE':
        appointment.consultation_type = 'TELEMEDICINE'
        appointment.save()

    room, _ = TeleconsultationRoom.objects.get_or_create(
        appointment=appointment,
        defaults={'is_active': True, 'call_status': 'WAITING'}
    )
    room.is_active = True
    room.save()

    return redirect('telemedicine:join_consultation', room_id=room.room_id)


@login_required
def join_consultation(request, room_id):
    room = get_object_or_404(TeleconsultationRoom, room_id=room_id)
    appointment = room.appointment
    user = request.user

    # Verify authorization (only attending doctor or registered patient)
    if user != appointment.doctor.user and user != appointment.patient.user and not user.is_staff:
        messages.error(request, "Unauthorized access to private tele-consultation room.")
        return redirect('core:dashboard')

    if not room.started_at:
        room.started_at = timezone.now()
        room.save()

    # Determine peer details
    if user.is_doctor:
        peer_name = appointment.patient.user.get_full_name() or appointment.patient.user.username
        peer_role = "Patient"
        is_initiator = True
    else:
        peer_name = f"Dr. {appointment.doctor.user.get_full_name()}"
        peer_role = f"Attending Doctor ({appointment.doctor.get_specialization_display()})"
        is_initiator = False

    chat_messages = room.chat_messages.select_related('sender').all()

    return render(request, 'telemedicine/consultation_room.html', {
        'room': room,
        'appointment': appointment,
        'user': user,
        'is_doctor': user.is_doctor,
        'is_initiator': is_initiator,
        'peer_name': peer_name,
        'peer_role': peer_role,
        'chat_messages': chat_messages,
    })


@csrf_exempt
@login_required
def webrtc_signal_api(request, room_id):
    """
    Dedicated bidirectional WebRTC Signaling Engine.
    Handles exchange of SDP Offer, SDP Answer, and ICE Candidates between Doctor & Patient.
    """
    room = get_object_or_404(TeleconsultationRoom, room_id=room_id)

    if request.method == 'POST':
        try:
            data = json.loads(request.body.decode('utf-8'))
            action = data.get('action')

            if action == 'offer':
                room.sdp_offer = data.get('sdp')
                room.offer_sender = request.user
                room.sdp_answer = None  # Clear previous answer
                room.answer_sender = None
                room.call_status = 'RINGING'
                room.save()
                return JsonResponse({'status': 'offer_saved'})

            elif action == 'answer':
                room.sdp_answer = data.get('sdp')
                room.answer_sender = request.user
                room.call_status = 'CONNECTED'
                room.save()
                return JsonResponse({'status': 'answer_saved'})

            elif action == 'candidate':
                candidate_data = data.get('candidate')
                if candidate_data:
                    WebRTCIceCandidate.objects.create(
                        room=room,
                        sender=request.user,
                        candidate_data=candidate_data
                    )
                return JsonResponse({'status': 'candidate_saved'})

            elif action == 'hangup':
                room.sdp_offer = None
                room.sdp_answer = None
                room.call_status = 'WAITING'
                room.save()
                room.ice_candidates.all().delete()
                return JsonResponse({'status': 'call_hungup'})

            elif action == 'reset':
                room.sdp_offer = None
                room.sdp_answer = None
                room.call_status = 'WAITING'
                room.save()
                room.ice_candidates.all().delete()
                return JsonResponse({'status': 'signaling_reset'})

            return JsonResponse({'error': 'unknown_action'}, status=400)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

    # GET request: poll for peer's offer/answer and new ICE candidates
    last_candidate_id = request.GET.get('last_candidate_id', 0)
    try:
        last_id = int(last_candidate_id)
    except ValueError:
        last_id = 0

    peer_offer = None
    if room.sdp_offer and room.offer_sender != request.user:
        peer_offer = room.sdp_offer

    peer_answer = None
    if room.sdp_answer and room.answer_sender != request.user:
        peer_answer = room.sdp_answer

    # Retrieve ICE candidates sent by peer that this client hasn't seen yet
    new_candidates_qs = room.ice_candidates.filter(
        id__gt=last_id
    ).exclude(sender=request.user)

    candidates_list = []
    max_id = last_id
    for c in new_candidates_qs:
        candidates_list.append(c.candidate_data)
        if c.id > max_id:
            max_id = c.id

    return JsonResponse({
        'call_status': room.call_status,
        'sdp_offer': peer_offer,
        'sdp_answer': peer_answer,
        'ice_candidates': candidates_list,
        'last_candidate_id': max_id,
        'is_active': room.is_active,
    })


@login_required
def send_chat_message(request, room_id):
    if request.method == 'POST':
        room = get_object_or_404(TeleconsultationRoom, room_id=room_id)
        msg_text = request.POST.get('message', '').strip()
        attachment = request.FILES.get('attachment')

        # Check if voice audio was uploaded as 'voice_note' or 'attachment'
        if not attachment:
            attachment = request.FILES.get('voice_note')

        if msg_text or attachment:
            chat_msg = ConsultationChatMessage.objects.create(
                room=room,
                sender=request.user,
                message=msg_text if msg_text else ("🎤 Voice Note" if attachment else ""),
                attachment=attachment
            )

            is_audio = False
            if chat_msg.attachment:
                ext = chat_msg.attachment.name.lower().split('.')[-1]
                if ext in ['webm', 'wav', 'mp3', 'ogg', 'm4a', 'aac']:
                    is_audio = True

            if request.headers.get('x-requested-with') == 'XMLHttpRequest' or request.POST.get('is_ajax') == '1':
                return JsonResponse({
                    'status': 'success',
                    'sender': request.user.get_full_name() or request.user.username,
                    'message': chat_msg.message,
                    'time': chat_msg.sent_at.strftime('%H:%M'),
                    'is_me': True,
                    'attachment_url': chat_msg.attachment.url if chat_msg.attachment else None,
                    'is_audio': is_audio
                })

        return redirect('telemedicine:join_consultation', room_id=room_id)
    return redirect('core:dashboard')


@login_required
def get_chat_messages_api(request, room_id):
    room = get_object_or_404(TeleconsultationRoom, room_id=room_id)
    messages_data = []
    
    for m in room.chat_messages.select_related('sender').all():
        is_audio = False
        if m.attachment:
            ext = m.attachment.name.lower().split('.')[-1]
            if ext in ['webm', 'wav', 'mp3', 'ogg', 'm4a', 'aac']:
                is_audio = True

        messages_data.append({
            'sender': m.sender.get_full_name() or m.sender.username,
            'message': m.message,
            'time': m.sent_at.strftime('%H:%M'),
            'is_me': m.sender == request.user,
            'attachment_url': m.attachment.url if m.attachment else None,
            'is_audio': is_audio
        })

    return JsonResponse({'messages': messages_data})


@login_required
def end_consultation(request, room_id):
    room = get_object_or_404(TeleconsultationRoom, room_id=room_id)
    if not request.user.is_doctor and not request.user.is_staff:
        messages.error(request, "Only the attending doctor can conclude the consultation.")
        return redirect('telemedicine:join_consultation', room_id=room_id)

    room.is_active = False
    room.call_status = 'ENDED'
    room.ended_at = timezone.now()
    room.save()

    messages.success(request, "Tele-consultation concluded. You may now issue the digital prescription.")
    return redirect('records:create_prescription', appointment_id=room.appointment.id)
