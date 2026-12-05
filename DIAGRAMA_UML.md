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
        +str CREADO
        +str EN_BODEGA
        +str EN_RUTA
        +str ENTREGADO
        +str CANCELADO
        +dict TRANSICIONES_PERMITIDAS
        +transicionar_a(nuevo_estado: str) None
        +ingresar_a_bodega() None
        +despachar_a_ruta() None
        +marcar_entregado() None
        +cancelar() None
    }

    class TransicionEstadoInvalidaError {
        +str mensaje
        +TransicionEstadoInvalidaError(mensaje: str)
    }

    Paquete ..> TransicionEstadoInvalidaError : lanza

    class PaqueteViewSet {
        +QuerySet queryset
        +Serializer serializer_class
        +create(request) Response
        +list(request) Response
        +retrieve(request, pk) Response
        +update(request, pk) Response
        +partial_update(request, pk) Response
        +ingresar_bodega(request, pk) Response
        +despachar_ruta(request, pk) Response
        +entregar(request, pk) Response
        +cancelar(request, pk) Response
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
        +Meta Meta
        +validate(attrs: dict) dict
    }

    PaqueteViewSet ..> PaqueteSerializer : utiliza
    PaqueteViewSet ..> Paquete : gestiona
    PaqueteViewSet ..> TransicionEstadoInvalidaError : captura
    PaqueteSerializer ..> Paquete : serializa y bloquea estado en PATCH/PUT