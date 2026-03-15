from django.contrib import admin
from django.http.request import HttpRequest
from .models import Home, Service, About, Category, Product, Contact

@admin.register(Home)
class HomeAdmin(admin.ModelAdmin):
    def has_add_permission(self, request: HttpRequest, obj=None) -> bool:
        return False
    
    def has_delete_permission(self, request: HttpRequest, obj= None) -> bool:
        return False
    
    #Champs à afficher
    fieldsets=(
        ('Informations générales', {
            'fields': ('site_name', 'chief_name', 'tagline')
        }),
        ('Apparence', {
            'fields': ('primary_color',),
            'classes': ('collapse',),  # Plié par défaut
        }),
    )

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    #On empêche d'ajouter ou supprimer (toujours une seule ligne)
    def has_add_permission(self, request: HttpRequest, obj=None) -> bool:
        return False
    
    def has_delete_permission(self, request: HttpRequest, obj=None) -> bool:
        return False
    
    fieldsets = (
        ('Coordonnées', {
            'fields': ('phone', 'email')
        }),
    )
    
@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display=["name","price","order","is_active"]
    list_editable=["order", "is_active"]
    list_filter=["is_active"]
    search_fields=["name","description"]

@admin.register(About)
class AdminABout(admin.ModelAdmin):
    def has_add_permission(self, request: HttpRequest, obj=None) -> bool:
        return False
    
    def has_delete_permission(self, request: HttpRequest, obj=None) -> bool:
        return False
    
    fieldsets=((None,{
        "fields": ("title","content","image")
    }),)

@admin.register(Category)
class AdminCategory(admin.ModelAdmin):
    list_display = [ 'name', 'order', 'is_active']
    list_editable=["order", "is_active"]
    list_filter = ['is_active']
    search_fields = ['name']

@admin.register(Product)
class AdminProduct(admin.ModelAdmin):
    list_display = [ 'name', "category", 'price', 'order', 'is_active']
    list_editable=["order", "is_active"]
    list_filter = ['is_active']
    search_fields = ['name']
    fieldsets = (
        ('Informations générales', {
            'fields': ('category', 'name', 'description', 'ingredients', 'price', 'image')
        }),
        ('Champs spécifiques', {
            'fields': ('size', 'sauce', 'other'),
            'classes': ('collapse',),
        }),
        ('Gestion', {
            'fields': ('order', 'is_active'),
        }),
    )