from rest_framework.routers import DefaultRouter
from .views import CartViewSet, CartItemViewSet

router = DefaultRouter()
router.register(r'cart-items', CartItemViewSet, basename='cart-items')
router.register(r'cart', CartViewSet, basename = 'cart') 

urlpatterns = router.urls
