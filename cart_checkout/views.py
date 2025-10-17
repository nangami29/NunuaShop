from django.shortcuts import render
from .models import Cart, CartItem
from rest_framework import viewsets, filters, permissions
from .serializers import CartSerializer, CartItemSerializer
# Create your views here.
class CartViewSet (viewsets.ModelViewSet):
    queryset = Cart.objects.all()
    serializer_class = CartSerializer
    filter_backends = [filters.OrderingFilter ]
    ordering_fields =['user', 'created_at']
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Cart.objects.filter(user = self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class CartItemViewSet (viewsets.ModelViewSet):
    queryset = CartItem.objects.all()
    serializer_class = CartItemSerializer 

    def get_queryset(self):
        # Show only the logged-in user’s items
        return CartItem.objects.filter(cart__user=self.request.user)
    