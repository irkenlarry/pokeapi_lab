# Memoria tecnica de lectura de Pokemon

## 1. Objetivo de esta parte

Aqui la idea fue pasar de una prueba fija de conexion a una consulta real de detalle Pokemon ingresando un valor por consola.

El archivo principal de esta iteracion es:

- `src/use_case/uc_02_get_pokemon_detail.py`

## 2. Flujo completo

El flujo actual de `uc_02` queda asi:

1. El usuario escribe un nombre o ID.
2. `uc_02_get_pokemon_detail.main()` recibe la entrada.
3. El caso de uso llama a `pokemon_service.get_pokemon_detail(...)`.
4. El servicio arma el endpoint y usa `pokeapi_client.get(...)`.
5. El cliente llama a PokeAPI.
6. La respuesta vuelve al servicio.
7. El servicio valida estado HTTP y transforma el JSON.
8. El caso de uso imprime una salida comun usando `print_use_case_result(...)`.

## 3. Responsabilidades por capa

### `uc_02_get_pokemon_detail.py`

Su responsabilidad actual es:

- pedir el dato al usuario
- invocar el servicio
- capturar errores de alto nivel
- imprimir un resultado uniforme

No construye URL, no parsea JSON crudo y no usa `requests` directamente.

### `pokemon_service.py`

Aqui deje la logica de lectura y transformacion.

Responsabilidades actuales:

- normalizar el valor ingresado
- validar que no venga vacio
- pedir el recurso `pokemon/{name_or_id}`
- revisar si el estado es `404`
- revisar si el estado es distinto de `200`
- extraer solo los campos que me interesan

La funcion principal es:

```python
get_pokemon_detail(name_or_id: str) -> PokemonDetail
```

## 4. Transformacion aplicada

Del JSON original de PokeAPI estoy armando una estructura mas chica con esta forma:

```python
{
    "name": ...,
    "height": ...,
    "weight": ...,
    "base_experience": ...,
    "types": [...],
}
```

En `types` hago una lista de nombres a partir de la estructura anidada de la API.

En esta vuelta ya deje ese contrato compartido en `src/models/contracts.py` bajo el nombre `PokemonDetail`. No cambia el comportamiento, pero si me da una referencia unica para servicio y caso de uso.

## 5. Relacion con `uc_01`

Tambien aproveche esta capa para refactorizar `uc_01_test_connection`.

En vez de llamar directo al cliente, ahora usa:

```python
test_connection()
```

que internamente reutiliza:

```python
get_pokemon_detail("pikachu")
```

Con eso los dos casos de uso ya siguen la misma idea de arquitectura.

## 6. Beneficios de esta decision

- `use_case` queda mas limpio
- el parsing no se repite
- los errores se pueden centralizar mejor
- la salida queda mas consistente
- futuras consultas pueden reutilizar el mismo servicio

## 7. Deuda tecnica abierta

- `PokemonDetail` ya ordena mejor este flujo, pero todavia faltaria hacer lo mismo en otros casos
- no hay cache ni reintentos
- no hay una capa de entrada separada para consola
- si mañana quiero otra salida, por ejemplo JSON o archivo, todavia tendria que adaptarla
