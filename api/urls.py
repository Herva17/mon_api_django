from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ClientViewSet, ProduitViewSet, VenteViewSet

router = DefaultRouter()
router.register(r'clients', ClientViewSet)
router.register(r'produits', ProduitViewSet)
router.register(r'ventes', VenteViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
