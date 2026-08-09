import json
import base64
import uuid
from datetime import datetime
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.core.files.base import ContentFile
from django.shortcuts import render
from .models import Session, Event, Capture

# ---------- Home view ----------
def home(request):
    return render(request, 'index.html')

# ---------- 1. Session Start (get_or_create) ----------
@csrf_exempt
def start_session(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        session_id = data.get('sessionId', str(uuid.uuid4()))
        started_at = data.get('startedAt', datetime.now().isoformat())
        
        session, created = Session.objects.get_or_create(
            session_id=session_id,
            defaults={'started_at': started_at}
        )
        return JsonResponse({'success': True, 'session_id': session.session_id, 'created': created})
    return JsonResponse({'error': 'Invalid method'}, status=405)

# ---------- 2. Event Log ----------
@csrf_exempt
def log_event(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        session_id = data.get('sessionId')
        state = data.get('state')
        ear = data.get('ear')
        message = data.get('message', '')
        
        try:
            session = Session.objects.get(session_id=session_id)
            Event.objects.create(
                session=session,
                state=state,
                ear=ear,
                message=message
            )
            return JsonResponse({'success': True})
        except Session.DoesNotExist:
            return JsonResponse({'error': 'Session not found'}, status=404)
    return JsonResponse({'error': 'Invalid method'}, status=405)

# ---------- 3. Capture Upload ----------
@csrf_exempt
def upload_capture(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        session_id = data.get('sessionId')
        image_data = data.get('image')
        filename = data.get('filename', 'capture.png')
        
        try:
            session = Session.objects.get(session_id=session_id)
            format, imgstr = image_data.split(';base64,')
            ext = format.split('/')[-1]
            file_name = f"capture_{datetime.now().strftime('%Y%m%d_%H%M%S')}.{ext}"
            
            capture = Capture.objects.create(
                session=session,
                filename=filename,
                image=ContentFile(base64.b64decode(imgstr), name=file_name)
            )
            return JsonResponse({'success': True, 'url': capture.image.url})
        except Session.DoesNotExist:
            return JsonResponse({'error': 'Session not found'}, status=404)
    return JsonResponse({'error': 'Invalid method'}, status=405)

# ---------- 4. Session End ----------
@csrf_exempt
def end_session(request, session_id):
    if request.method == 'PUT':
        data = json.loads(request.body)
        ended_at = data.get('endedAt', datetime.now().isoformat())
        total_checks = data.get('totalChecks', 0)
        total_alerts = data.get('totalAlerts', 0)
        distribution = data.get('distribution', {})
        
        try:
            session = Session.objects.get(session_id=session_id)
            session.ended_at = ended_at
            session.total_checks = total_checks
            session.total_alerts = total_alerts
            session.distribution = distribution
            session.save()
            return JsonResponse({'success': True})
        except Session.DoesNotExist:
            return JsonResponse({'error': 'Session not found'}, status=404)
    return JsonResponse({'error': 'Invalid method'}, status=405)