
# DIAGRAMA DE CLASES UML

```mermaid
classDiagram

    class Paquete {
        +str codigo
        +str destinatario
        +str direccion_destino
        -str _estado
        +datetime fecha_creacion
        +datetime fecha_actualizacion

        +str estado
        +transicionar_a(nuevo_estado: str) None

        +CREADO
        +EN_BODEGA
        +EN_RUTA
        +ENTREGADO
        +CANCELADO

        +TRANSICIONES_PERMITIDAS
    }

    class TransicionEstadoInvalidaError {
        +str mensaje
        +TransicionEstadoInvalidaError(mensaje: str)
    }

    Paquete ..> TransicionEstadoInvalidaError : utiliza


    class PaqueteViewSet {
        +queryset
        +serializer_class
        +create(request)
        +list(request)
        +retrieve(request, pk)
        +update(request, pk)
        +partial_update(request, pk)
        +ingresar_bodega(request, pk)
        +despachar_ruta(request, pk)
        +entregar(request, pk)
        +cancelar(request, pk)
    }

    class PaqueteSerializer {
        +Meta
        +validate(attrs)
    }

    PaqueteViewSet ..> PaqueteSerializer : utiliza
    PaqueteViewSet ..> Paquete : gestiona
    PaqueteViewSet ..> TransicionEstadoInvalidaError : captura
    PaqueteSerializer ..> Paquete : serializa
```
