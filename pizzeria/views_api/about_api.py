from rest_framework.views import APIView
from rest_framework.response import Response
from ..models import About
from ..serializers import AboutSerializer

class AboutData(APIView):
    def get(self, request):
        return Response(AboutSerializer(About.load()).data)