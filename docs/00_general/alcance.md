# Alcance del laboratorio

## 1. Objetivo general

En este laboratorio estoy usando la PokeAPI como pretexto para practicar una estructura basica de aplicacion en Python. Mi interes no es solo "hacer peticiones", sino separar responsabilidades desde temprano:

- configuracion
- cliente HTTP
- servicios
- casos de uso
- utilidades
- pruebas

## 2. Alcance funcional actual

Hasta este punto, el alcance real del proyecto si incluye:

- probar conectividad contra PokeAPI
- consultar detalle de un Pokemon por nombre o ID
- inspeccionar campos de un endpoint generico
- exportar un reporte de inspeccion a archivo
- manejar errores esperados con clases propias
- correr pruebas unitarias sobre piezas principales

## 3. Alcance tecnico actual

Lo que ya estoy considerando parte del laboratorio:

- menu por consola como punto de entrada
- `requests` como cliente HTTP
- timeout configurable
- transformacion basica de respuestas JSON
- salida estandarizada para los casos de uso
- generacion de archivos `.log` en `data/output`

## 4. Lo que todavia no entra como entregable real

Aunque la estructura ya deja espacio para crecer, todavia no estoy contando como implementado:

- paginacion real de Pokemon en `UC 03`
- validacion de datos faltantes en `UC 04`
- exportacion de resumen Pokemon en `UC 05`
- plan de cambios automatizado en `UC 06`
- relaciones de especie o evolucion ya resueltas en servicios
- interfaz web o API propia

## 5. Limites que me puse

Para no dispersarme, en esta etapa estoy evitando:

- meter persistencia o base de datos
- crear modelos complejos si un `dict` todavia me alcanza
- sobrearquitectura para un laboratorio pequeno
- depender de demasiadas librerias externas

## 6. Resultado esperado de esta etapa

Al cerrar esta fase, lo que si quiero tener claro es:

- una base funcional y ordenada
- dos o tres flujos reales que se puedan ejecutar
- errores entendibles
- documentacion que refleje el estado verdadero del repo
- pruebas suficientes para modificar sin romper lo basico
