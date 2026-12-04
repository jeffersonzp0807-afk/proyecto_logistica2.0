from rest_framework import mixins, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .exceptions import TransicionEstadoInvalidaError
from .models import Paquete
from .serializers import PaqueteSerializer

class PaqueteViewSet(
    mixins.CreateModelMixin,
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    viewsets.GenericViewSet,
):
    queryset = Paquete.objects.all()
    serializer_class = PaqueteSerializer



    @action(detail=True, methods=["post"])
    def cancelar(self, request, pk=None):
        paquete = self.get_object()
        try:
            paquete.cancelar()
        except TransicionEstadoInvalidaError as exc:
            return Response(
                {"error": str(exc)},
                status=status.HTTP_400_BAD_REQUEST,
            )
        serializer = self.get_serializer(paquete)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @action(detail=True, methods=["post"], url_path="ingresar-bodega")
    def ingresar_bodega(self, request, pk=None):
        paquete = self.get_object()
        try:
            paquete.ingresar_a_bodega()
        except TransicionEstadoInvalidaError as exc:
            return Response(
                {"error": str(exc)},
                status=status.HTTP_400_BAD_REQUEST,
            )
        serializer = self.get_serializer(paquete)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @action(detail=True, methods=["post"], url_path="despachar-ruta")
    def despachar_ruta(self, request, pk=None):
        paquete = self.get_object()
        try:
            paquete.despachar_a_ruta()
        except TransicionEstadoInvalidaError as exc:
            return Response(
                {"error": str(exc)},
                status=status.HTTP_400_BAD_REQUEST,
            )
        serializer = self.get_serializer(paquete)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @action(detail=True, methods=["post"], url_path="entregar")
    def entregar(self, request, pk=None):
        paquete = self.get_object()
        try:
            paquete.marcar_entregado()
        except TransicionEstadoInvalidaError as exc:
            return Response(
                {"error": str(exc)},
                status=status.HTTP_400_BAD_REQUEST,
            )
        serializer = self.get_serializer(paquete)
        return Response(serializer.data, status=status.HTTP_200_OK)