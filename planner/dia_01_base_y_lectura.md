# Dia 01 - base y lectura

## Objetivo del dia

Dejar una base minima que no fuera solo un script suelto y cerrar la primera lectura util contra PokeAPI.

## Lo que me propuse

1. armar la estructura inicial del proyecto
2. centralizar configuracion
3. crear un cliente HTTP simple
4. montar un menu principal
5. dejar una primera consulta real de Pokemon

## Lo que termino quedando

- `src/main.py` como entrypoint por consola
- `src/config/settings.py` para URL base y timeout
- `src/clients/pokeapi_client.py` para GET reutilizable
- `uc_01` para prueba de conexion
- `uc_02` para detalle Pokemon
- `pokemon_service.py` para mover logica fuera del caso de uso

## Decision importante del dia

Decidi que cada caso de uso expusiera `main()`. Eso me simplifico el menu y me permitio dejar una convencion facil de repetir.

Tambien preferi mover la transformacion del JSON a servicio, porque el caso de uso se empezaba a ensuciar demasiado rapido.

## Pendientes que deje abiertos

- listar paginas de Pokemon
- cubrir mas campos del detalle
- definir mejor la parte de validaciones
- agregar pruebas con mas disciplina
