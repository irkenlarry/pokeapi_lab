# Dia 02 - JSON, filtros y validaciones

## Objetivo del dia

Hacer que la lectura no dependiera de respuestas crudas y empezar a tratar errores de forma mas controlada.

## Lo que me propuse

1. validar entradas de usuario
2. distinguir errores de red y errores de negocio
3. definir una salida comun
4. agregar pruebas unitarias sobre lo mas delicado

## Lo que si avance

- normalizacion de entrada en `pokemon_service.py`
- errores propios para cliente y servicio
- deteccion de `404` para Pokemon inexistente
- helper `print_use_case_result(...)`
- pruebas unitarias para cliente, servicio y casos de uso

## Lo que aprendi aqui

El punto donde mas valio la pena meter criterio no fue el `use_case`, sino el `service`. Ahi es donde realmente puedo decidir si una respuesta es valida, si un dato esta vacio o si un error merece un nombre propio.

## Cosas que siguen pendientes

- validaciones mas ricas que solo vacio o no vacio
- pruebas de integracion contra la API real
- menu principal cubierto por pruebas
- uso de modelos mas formales en lugar de puros `dict`
