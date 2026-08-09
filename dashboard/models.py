from django.db import models
import uuid

# Session (Ek baar monitoring start karne se leke stop tak)
class Session(models.Model):
    session_id = models.CharField(max_length=100, unique=True, default=uuid.uuid4)
    started_at = models.DateTimeField()
    ended_at = models.DateTimeField(null=True, blank=True)
    total_checks = models.IntegerField(default=0)
    total_alerts = models.IntegerField(default=0)
    distribution = models.JSONField(default=dict)  # {"aware": 10, "caution": 2, "danger": 1}

    def __str__(self):
        return self.session_id

# Event Log (Har state change, drowsy, asleep, etc.)
class Event(models.Model):
    session = models.ForeignKey(Session, on_delete=models.CASCADE, related_name='events')
    timestamp = models.DateTimeField(auto_now_add=True)
    state = models.CharField(max_length=20)  # aware, caution, danger, nosignal
    ear = models.FloatField(null=True, blank=True)
    message = models.TextField(blank=True)

    def __str__(self):
        return f"{self.state} at {self.timestamp}"

# Sleep Capture (Asleep alert ke waqt ki image)
class Capture(models.Model):
    session = models.ForeignKey(Session, on_delete=models.CASCADE, related_name='captures')
    timestamp = models.DateTimeField(auto_now_add=True)
    image = models.ImageField(upload_to='captures/')  # Media/captures/ folder mein save hogi
    filename = models.CharField(max_length=255)

    def __str__(self):
        return self.filename