
from django.db import models
from .exceptions import TransicionEstadoInvalidaError

# Constantes de estados
CREADO = 'Creado'
EN_BODEGA = 'En Bodega'
EN_RUTA = 'En Ruta'
ENTREGADO = 'Entregado'
CANCELADO = 'Cancelado'


# Reglas de transicion
TRANSICIONES_PERMITIDAS = {
    CREADO: {EN_BODEGA, CANCELADO},
    EN_BODEGA: {EN_RUTA, CANCELADO},
    EN_RUTA: {ENTREGADO},
    ENTREGADO: set(),
    CANCELADO: set(),
}


class Paquete(models.Model):

    codigo = models.CharField(max_length=50, unique=True)

    destinatario = models.CharField(max_length=150)

    direccion_destino = models.CharField(max_length=255)

    _estado = models.CharField(
        max_length=20,
        choices=[
            (CREADO, 'Creado'),
            (EN_BODEGA, 'En Bodega'),
            (EN_RUTA, 'En Ruta'),
            (ENTREGADO, 'Entregado'),
            (CANCELADO, 'Cancelado'),
        ],
        default=CREADO,
        db_column='estado'
    )

    fecha_creacion = models.DateTimeField(auto_now_add=True)

    fecha_actualizacion = models.DateTimeField(auto_now=True)

    @property
    def estado(self):
        return self._estado

    def transicionar_a(self, nuevo_estado):

        estado_actual = self._estado

        estados_permitidos = TRANSICIONES_PERMITIDAS.get(
            estado_actual, set()
        )

        if nuevo_estado not in estados_permitidos:
            raise TransicionEstadoInvalidaError(
                f"No se puede cambiar el estado de "
                f"{estado_actual} a {nuevo_estado}."
            )

        self._estado = nuevo_estado

        self.save(update_fields=['_estado', 'fecha_actualizacion'])

    def cancelar(self):
        self.transicionar_a(CANCELADO)

    def ingresar_a_bodega(self):
        self.transicionar_a(EN_BODEGA)

    def despachar_a_ruta(self):
        self.transicionar_a(EN_RUTA)

    def marcar_entregado(self):
        self.transicionar_a(ENTREGADO)

    def __str__(self):
        return self.codigo