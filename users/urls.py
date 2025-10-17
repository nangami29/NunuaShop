from django.urls import path 
from . import views 
from .views import SignUpView,  AddressViewSet
from django.contrib.auth.views import LoginView, LogoutView
from rest_framework.routers import DefaultRouter

urlpatterns = [
    path('signup/', SignUpView.as_view(), name='signup'),
]

urlpatterns = [
    path('login/', LoginView.as_view(template_name= 'registration/login.html'), name='login'),
    path('logout/', LogoutView.as_view(), name = 'logout'),
]

router = DefaultRouter()
router.register('addresses', AddressViewSet, basename='address')

urlpatterns = router.urls