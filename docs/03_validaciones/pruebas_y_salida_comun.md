# Pruebas y salida comun

## 1. Que deje cubierto

En esta iteracion tambien meti una base de pruebas unitarias y un formato comun para imprimir resultados en consola.

Las pruebas quedaron en:

- `tests/test_pokeapi_client.py`
- `tests/test_pokemon_service.py`
- `tests/test_use_cases.py`

## 2. Que estoy probando

### Cliente HTTP

Estoy probando que:

- la URL se arme bien
- el timeout configurado si se use
- un timeout se convierta en `PokeApiTimeoutError`
- un error general de `requests` se convierta en `PokeApiClientError`

### Servicio

Estoy probando que:

- se normalice la entrada
- se valide vacio
- `404` lance `PokemonNotFoundError`
- otro estado raro lance `PokemonServiceError`
- la respuesta quede transformada al formato que necesito

### Casos de uso

Estoy probando que:

- `uc_01` imprima salida OK cuando todo sale bien
- `uc_01` imprima salida ERROR cuando el servicio falla
- `uc_02` imprima salida OK con detalle Pokemon
- `uc_02` imprima salida ERROR si ocurre un problema esperado

## 3. Salida comun

Para evitar que cada caso de uso imprimiera cosas distintas, deje un helper en:

- `src/utils/helpers.py`

La funcion es:

```python
print_use_case_result(...)
```

La salida sigue esta idea:

```text
=== Titulo ===
Estado: OK o ERROR
Mensaje: ...
Campo: valor
```

## 4. Por que me sirvio hacer esto

Esto me ayuda por dos lados:

- el codigo de los casos de uso queda mas parejo
- probarlos es mas facil porque ya hay una salida mas predecible

## 5. Comando de verificacion

La suite actual se puede correr con:

```bash
python -m unittest discover -s tests -v
```

En esta vuelta quedaron pasando 12 pruebas.

## 6. Lo que todavia no cubro

- no hay pruebas integrales contra la API real
- no hay medicion de cobertura
- no hay fixtures mas elaborados
- no estoy probando `main.py` como menu completo

Pero para el punto actual del proyecto, esta base ya me alcanza para avanzar con menos miedo a romper lo anterior.
