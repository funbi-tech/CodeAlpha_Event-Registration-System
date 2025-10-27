from rest_framework import serializers
from .models import Event, EventRegistration



class EventRegistrationSerializer(serializers.ModelSerializer):
    class Meta:
        model = EventRegistration
        fields = "__all__" 

class EventSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        fields = "__all__"