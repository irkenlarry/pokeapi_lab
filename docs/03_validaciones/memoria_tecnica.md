# Memoria tecnica de validaciones y errores

## 1. Objetivo

Aqui lo que busque fue dejar una ruta de errores un poco mas limpia y predecible.

La idea fue:

- encapsular errores HTTP de infraestructura
- separar errores de negocio o validacion
- hacer que los casos de uso no conozcan detalles de `requests`

## 2. Excepciones agregadas

En `src/utils/exceptions.py` deje estas clases:

### Errores de cliente PokeAPI

- `PokeApiError`
- `PokeApiTimeoutError`
- `PokeApiClientError`

Estas cubren problemas de comunicacion con la API externa.

### Errores de servicio Pokemon

- `PokemonServiceError`
- `PokemonValidationError`
- `PokemonNotFoundError`

Estas cubren problemas del flujo de lectura y validacion del dominio actual.

## 3. Donde se lanza cada error

### En `pokeapi_client.py`

- Si `requests.get(...)` tarda demasiado, se lanza `PokeApiTimeoutError`.
- Si ocurre otro `RequestException`, se lanza `PokeApiClientError`.

### En `pokemon_service.py`

- Si el valor recibido esta vacio, se lanza `PokemonValidationError`.
- Si PokeAPI responde `404`, se lanza `PokemonNotFoundError`.
- Si responde un codigo distinto de `200` y distinto de `404`, se lanza `PokemonServiceError`.

## 4. Donde se capturan

Los casos de uso `uc_01` y `uc_02` capturan errores de alto nivel con este enfoque:

```python
except (PokeApiError, PokemonServiceError) as exc:
```

Con eso el caso de uso solo decide:

- mostrar salida de error
- terminar el flujo

No necesita saber si el error vino de timeout, validacion o estado HTTP raro, aunque el mensaje si conserva ese contexto.

Arriba de eso, en `src/main.py`, deje de capturar `Exception` generica. Si aparece un error no esperado prefiero que reviente visible en desarrollo en lugar de taparlo con un mensaje demasiado amable.

## 5. Beneficio tecnico

Esta separacion me deja varias ventajas:

- no acoplar `use_case` a `requests`
- centralizar decisiones sobre estados HTTP
- facilitar pruebas unitarias
- tener mensajes mas controlados
- no esconder bugs reales desde el menu principal

## 6. Punto pendiente

Aunque ya hay excepciones propias, todavia no estoy usando una jerarquia mas rica con codigos o metadata extra. Si el proyecto crece, probablemente me convenga agregar:

- codigo interno del error
- origen
- contexto del endpoint consultado
