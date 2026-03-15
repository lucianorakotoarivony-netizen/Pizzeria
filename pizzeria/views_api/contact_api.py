from rest_framework.views import APIView
from rest_framework.response import Response
from ..models import Contact
from ..serializers import ContactSerializer

class ContactData(APIView):
    def get(self, request):
        return Response(ContactSerializer(Contact.load()).data)