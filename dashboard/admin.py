from django.contrib import admin
from .models import Session, Event, Capture

@admin.register(Session)
class SessionAdmin(admin.ModelAdmin):
    list_display = ('session_id', 'started_at', 'ended_at', 'total_checks', 'total_alerts')
    search_fields = ('session_id',)
    list_filter = ('started_at', 'ended_at')

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('session', 'timestamp', 'state', 'ear', 'message')
    list_filter = ('state', 'timestamp')
    search_fields = ('message',)

@admin.register(Capture)
class CaptureAdmin(admin.ModelAdmin):
    list_display = ('session', 'timestamp', 'filename', 'image')
    list_filter = ('timestamp',)