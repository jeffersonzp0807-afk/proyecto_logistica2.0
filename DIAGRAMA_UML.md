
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
```
