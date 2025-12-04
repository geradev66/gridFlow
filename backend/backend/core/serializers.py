from rest_framework import serializers
from .models import Cliente
from .models import Proyectos
from .models import Servicios
from .models import CotizacionItem
from .models import Cotizacion
from .models import UserProfile


class UserProfileSerializer(serializers.ModelSerializer):
    imagen_url = serializers.SerializerMethodField()

    class Meta:
        model = UserProfile
        fields = [
            'id',
            'user',
            'fecha_nacimiento',
            'telefono',
            'domicilio',
            'pais',
            'estado',
            'notas',
            'nombre',
            'correo',
            'imagen',
            'imagen_url',  # <-- IMPORTANTE
        ]

    def get_imagen_url(self, obj):
        request = self.context.get("request")
        if obj.imagen:
            return request.build_absolute_uri(obj.imagen.url)
        return None

class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = '__all__'

class ProyectosSerializer(serializers.ModelSerializer):
    class Meta:
        model = Proyectos
        fields = '__all__'

class ServiciosSerializer(serializers.ModelSerializer):
    class Meta:
        model = Servicios
        fields = '__all__'


class CotizacionItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = CotizacionItem
        fields = '__all__'

class CotizacionSerializer(serializers.ModelSerializer):
    items = CotizacionItemSerializer(many=True)
    class Meta:
        model = Cotizacion
        fields = '__all__'
    def create(self, validated_data):
        items_data = validated_data.pop('items')
        cotizacion = Cotizacion.objects.create(**validated_data)
        for item_data in items_data:
            CotizacionItem.objects.create(cotizacion=cotizacion, **item_data)
        return cotizacion
