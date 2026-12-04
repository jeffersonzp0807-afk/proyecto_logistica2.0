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
        read_only_fields = [
            'id',
            'estado',
            'fecha_creacion',
            'fecha_actualizacion',
        ]



    def validate(self, attrs):
        if self.instance is not None and "estado" in self.initial_data:
            raise serializers.ValidationError(
                {"estado": "No se permite modificar el estado directamente mediante PATCH o PUT."}
            )
        return attrs