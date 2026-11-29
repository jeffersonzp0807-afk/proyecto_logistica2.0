from rest_framework import serializers
from .models import Paquete


class PaqueteSerializer(serializers.ModelSerializer):

    estado = serializers.CharField(read_only=True)

    class Meta:
        model = Paquete

        fields = [
            'id',
            'codigo',
            'destinatario',
            'direccion_destino',
            'estado',
            'fecha_creacion',
            'fecha_actualizacion',
        ]