from django.shortcuts import render
from django.views.generic import CreateView
from  django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.contrib.auth.backends import BaseBackend
from .serializers import AddressSerializer
from rest_framework import viewsets, permissions, filters
from .models import Address
# Create your view
class SignUpView(CreateView):
    form_class = UserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'registration/signup.html'



class AddressViewSet(viewsets.ModelViewSet):
    serializer_class = AddressSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['city', 'region', 'address_line']
    ordering_fields = ['created_at', 'city', 'region']
    ordering = ['-is_default', '-created_at']

    def get_queryset(self):
        # Users see only their own addresses
        return Address.objects.filter(user=self.request.user)

