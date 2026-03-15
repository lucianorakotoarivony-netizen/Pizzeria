from django.urls import path
from .views_api import HomeData, ContactData, AboutData, ServiceDetail, ServiceList, ProducDetail, ProductList, CategoryList

urlpatterns=[
    path('home/', HomeData.as_view(), name = "home"),
    path('contact/', ContactData.as_view(), name = "contact"),
    path('about/', AboutData.as_view(), name ="about"),
    path('category/', CategoryList.as_view(), name = "category-list"),
    path('services/', ServiceList.as_view(), name = "services-list"),
    path('services/<int:pk>/', ServiceDetail.as_view(), name = "services-detail"),
    path('products/', ProductList.as_view(), name = "products-list"),
    path('products/<int:pk>/', ProducDetail.as_view(), name = "product-detail"),
]