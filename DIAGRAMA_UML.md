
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
        +ingresar_a_bodega() None
        +despachar_a_ruta() None
        +marcar_entregado() None
        +cancelar() None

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
        <<ModelSerializer>>
        +int id read_only
        +str codigo
        +str destinatario
        +str direccion_destino
        +str estado read_only
        +datetime fecha_creacion read_only
        +datetime fecha_actualizacion read_only
        +Meta
        +validate(attrs) dict
    }

    PaqueteViewSet ..> PaqueteSerializer : utiliza
    PaqueteViewSet ..> Paquete : gestiona
    PaqueteViewSet ..> TransicionEstadoInvalidaError : captura
    PaqueteSerializer ..> Paquete : serializa
```