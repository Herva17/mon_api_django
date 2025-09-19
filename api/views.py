# api/views.py
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated  # optionnel si tu veux sécuriser
from .models import Client, Produit, Vente
from .serializers import ClientSerializer, ProduitSerializer, VenteSerializer, VenteCreateSerializer


# -------------------------------
# ViewSet pour Client
# -------------------------------
class ClientViewSet(viewsets.ModelViewSet):
    queryset = Client.objects.all()
    serializer_class = ClientSerializer
    # permission_classes = [IsAuthenticated]  # Décommente si besoin


# -------------------------------
# ViewSet pour Produit
# -------------------------------
class ProduitViewSet(viewsets.ModelViewSet):
    queryset = Produit.objects.all()
    serializer_class = ProduitSerializer
    # permission_classes = [IsAuthenticated]


# -------------------------------
# ViewSet pour Vente
# -------------------------------
class VenteViewSet(viewsets.ModelViewSet):
    queryset = Vente.objects.select_related('client', 'produit').all()
    # select_related améliore la performance pour les relations ForeignKey

    def get_serializer_class(self):
        # Utilise VenteSerializer pour list/retrieve (lecture)
        # Utilise VenteCreateSerializer pour create/update (écriture)
        if self.action in ['list', 'retrieve']:
            return VenteSerializer
        return VenteCreateSerializer
