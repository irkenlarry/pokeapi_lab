# Hallazgos de validaciones y manejo de errores

## 1. Ya no estoy dejando pasar errores de red crudos

Una mejora importante de esta iteracion fue que `pokeapi_client.py` ya no deja salir directo las excepciones de `requests` sin contexto.

Ahora hago mapeo a errores propios:

- `PokeApiTimeoutError`
- `PokeApiClientError`

Eso me ayuda a no mezclar errores de libreria externa con errores del proyecto.

## 2. Tambien ya hay validaciones de entrada en la capa de servicio

En `pokemon_service.py` estoy validando que el nombre o ID no venga vacio. Si viene vacio, levanto:

- `PokemonValidationError`

Eso evita hacer peticiones innecesarias a la API.

## 3. Ya separo mejor tipos de fallo

En esta iteracion ya estoy distinguiendo al menos estos escenarios:

- entrada invalida
- Pokemon no encontrado
- timeout
- fallo general de conexion
- estado HTTP inesperado

Eso hace mas claro que mensaje mostrar y donde tratar cada problema.

## 4. Hallazgo util para la arquitectura

El mejor lugar para validar y decidir que error lanzar no fue el `use_case`, sino el `service`.

Mi razon aqui fue simple:

- el `use_case` deberia orquestar
- el `service` deberia saber que significa una respuesta valida o invalida

## 5. Limitaciones actuales

- Todavia no uso `response.raise_for_status()`.
- No estoy diferenciando todos los codigos HTTP, solo `404` y el resto.
- No tengo logging.
- Los mensajes estan pensados para consola, no para API o UI grafica.

## 6. Conclusión practica

Con esto el proyecto ya paso de "si falla, truena o imprime lo que caiga" a una base donde al menos ya tengo errores con nombre y responsabilidad mas clara.
