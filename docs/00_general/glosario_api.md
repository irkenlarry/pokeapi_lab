# Glosario rapido de API y del proyecto

## API

Interfaz que expone datos o acciones para que otro sistema las consuma. En este proyecto, la API externa es PokeAPI.

## Endpoint

Ruta concreta que se consulta dentro de una API.

Ejemplos en este repo:

- `pokemon/pikachu`
- `pokemon/25`
- `pokemon-species/25`

## Request

Peticion que envio a la API. Aqui, por ahora, estoy usando peticiones `GET`.

## Response

Respuesta que devuelve la API. Incluye al menos:

- codigo HTTP
- headers
- cuerpo de respuesta

## JSON

Formato de datos que devuelve PokeAPI en las respuestas que estoy consumiendo. En Python normalmente lo termino leyendo como `dict` o `list`.

## Status code

Codigo HTTP que indica el resultado general de la peticion.

Los que mas me importan aqui son:

- `200`: respuesta correcta
- `404`: recurso no encontrado

## Timeout

Tiempo maximo que espero antes de considerar que una peticion tardo demasiado. En este proyecto se configura con `REQUEST_TIMEOUT`.

## Cliente HTTP

Pieza de codigo que se encarga de hablar con la API externa. Aqui esa responsabilidad vive en `src/clients/pokeapi_client.py`.

## Servicio

Capa donde concentro validacion, interpretacion de respuestas y transformacion de datos. Ejemplos actuales:

- `pokemon_service.py`
- `api_inspection_service.py`

## Caso de uso

Flujo ejecutable desde consola que representa una accion puntual del usuario.

Ejemplos:

- probar conexion
- consultar detalle de un Pokemon
- inspeccionar campos de un endpoint

## Normalizar entrada

Limpiar o adaptar el valor que ingresa el usuario antes de usarlo. En este proyecto normalmente implica aplicar `strip()` y, en algunos casos, `lower()`.

## Exportar

Guardar un resultado en archivo. De momento el proyecto exporta reportes de inspeccion a `data/output`.

## DTO o modelo

Forma mas estricta de representar datos del dominio. Aun no los estoy usando; por ahora sigo con `dict` porque el laboratorio todavia es pequeno.
