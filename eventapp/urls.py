from django.urls import path,include
from .views import EventRegistrationViewSet, EventViewSet
from rest_framework.routers import DefaultRouter


router = DefaultRouter()
router.register(r'register', EventRegistrationViewSet, basename='register')
router.register(r'events', EventViewSet, basename='events')

urlpatterns = [
    path("api/", include(router.urls)), 
]
