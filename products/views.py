from django.shortcuts import render
from rest_framework import viewsets, filters
from .serializers import ProductSerializer, CartegorySerializer
from .models import Product, Category
from .permissions import IsAuthorOrReadOnly
# Create your views here.
#product list
class ProductViewSet(viewsets.ModelViewSet):
    queryset =Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthorOrReadOnly]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['product_name', 'in_stock', 'price']
    ordering_fields = [
        'price', 'created_at', 'product_name'
    ]


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CartegorySerializer
    filter_backends = [filters.SearchFilter]
    search_fields =['cartegory_name']
    
