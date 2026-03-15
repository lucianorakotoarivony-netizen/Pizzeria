from rest_framework import serializers
from .models import Service, About, Contact, Product, Category, Home

class HomeSerializer(serializers.ModelSerializer):
    class Meta:
        model=Home
        fields=["site_name","chief_name","tagline",
                "availability", "primary_color"]
        
class AboutSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()
    class Meta:
        model=About
        fields=["title","content","image"]
    def get_image(self, obj):
        if obj.image:
            return obj.image.url
        return None
    
class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model=Contact
        fields=["phone","email"]

class ProductSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()
    is_on_quote= serializers.SerializerMethodField()
    class Meta:
        model = Product
        fields = ["id", "name", "category", "description", "is_on_quote", "ingredients", "price" ,"image", "size", "sauce", "other"]
    def get_image(self, obj):
        if obj.image:
            return obj.image.url
        return None
    def get_is_on_quote(self, obj):
        return obj.price is None or obj.price==0
    

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields=["id", "name"]

class ServiceSerializer(serializers.ModelSerializer):
    is_on_quote=serializers.SerializerMethodField()
    class Meta:
        model = Service
        fields=["id", "name", "description", "price", "is_on_quote", "icon", "order"]
    def get_is_on_quote(self, obj):
        return obj.price is None or obj.price==0