from rest_framework import generics
from ..models import Service
from ..serializers import ServiceSerializer

class ServiceList(generics.ListAPIView):
    serializer_class = ServiceSerializer

    def get_queryset(self):
        return Service.objects.filter(is_active = True)
    
class ServiceDetail(generics.RetrieveAPIView):
    serializer_class = ServiceSerializer

    def get_queryset(self):
        return Service.objects.filter(is_active = True)