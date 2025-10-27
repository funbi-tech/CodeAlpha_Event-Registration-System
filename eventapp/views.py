from django.shortcuts import render
from .models import Event, EventRegistration
from .serializers import EventSerializer, EventRegistrationSerializer
from rest_framework import viewsets
# Create your views here.

class EventRegistrationViewSet(viewsets.ModelViewSet):
    queryset = EventRegistration.objects.all()
    serializer_class = EventRegistrationSerializer

class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.all()
    serializer_class = EventSerializer


