from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # <-- ADD THIS LINE
    path('api/sessions/start/', views.start_session, name='start_session'),
    path('api/events/', views.log_event, name='log_event'),
    path('api/captures/', views.upload_capture, name='upload_capture'),
    path('api/sessions/<str:session_id>/end/', views.end_session, name='end_session'),
]