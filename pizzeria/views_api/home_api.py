from rest_framework.views import APIView
from rest_framework.response import Response
from ..models import Home
from ..serializers import HomeSerializer

class HomeData(APIView):
    def get(self, request):
        return Response(HomeSerializer(Home.load()).data)