from rest_framework import generics
from ..models import Product
from ..serializers import ProductSerializer

class ProductList(generics.ListAPIView):
    serializer_class = ProductSerializer
    def get_queryset(self):
        queryset = Product.objects.filter(is_active=True)
        category_id= self.request.query_params.get('category')
        if category_id:
            queryset=queryset.filter(category=category_id)
        return queryset

class ProducDetail(generics.RetrieveAPIView):
    serializer_class= ProductSerializer
    def get_queryset(self):
        return Product.objects.filter(is_active = True)