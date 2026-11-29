from rest_framework import mixins, viewsets
from .models import Paquete
from .serializers import PaqueteSerializer


class PaqueteViewSet(
    mixins.CreateModelMixin,
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    viewsets.GenericViewSet
):
    queryset = Paquete.objects.all()
    serializer_class = PaqueteSerializer