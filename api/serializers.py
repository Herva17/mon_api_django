# api/serializers.py
from rest_framework import serializers
from .models import Client, Produit, Vente

# -------------------------------
# Serializer pour le modèle Client
# -------------------------------
class ClientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Client
        fields = '__all__'


# -------------------------------
# Serializer pour le modèle Produit
# -------------------------------
class ProduitSerializer(serializers.ModelSerializer):
    class Meta:
        model = Produit
        fields = '__all__'


# -------------------------------
# Serializer pour la lecture d'une Vente avec détails Client et Produit
# -------------------------------
class VenteSerializer(serializers.ModelSerializer):
    client = ClientSerializer(read_only=True)
    produit = ProduitSerializer(read_only=True)

    class Meta:
        model = Vente
        fields = '__all__'


# -------------------------------
# Serializer pour la création d'une Vente
# -------------------------------
class VenteCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vente
        fields = '__all__'

    # Validation des relations
    def validate(self, attrs):
        client = attrs.get('client')
        produit = attrs.get('produit')

        if not Client.objects.filter(id=client.id).exists():
            raise serializers.ValidationError({"client": "Client non trouvé."})

        if not Produit.objects.filter(id=produit.id).exists():
            raise serializers.ValidationError({"produit": "Produit non trouvé."})

        return attrs


# -------------------------------
# Optionnel : Serializer pour la mise à jour partielle
# -------------------------------
class VenteUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vente
        fields = '__all__'
        read_only_fields = ('id',)  # On ne peut pas modifier l'ID

