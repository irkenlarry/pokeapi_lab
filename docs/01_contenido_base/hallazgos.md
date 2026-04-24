# Hallazgos del estado actual

## 1. Objetivo visible del proyecto

El proyecto apunta a trabajar con la PokeAPI a traves de casos de uso concretos. La estructura actual sugiere un enfoque por capas simples:

- `config`: constantes globales
- `clients`: acceso HTTP a la API externa
- `use_case`: flujos que ejecuta el usuario
- `services`: capa intermedia planeada, pero aun sin implementar
- `utils`: utilidades futuras, aun sin implementar

## 2. Estado funcional actual

En este momento solo hay un caso de uso con comportamiento real:

- `uc_01_test_connection`

Ese caso de uso:

- hace una peticion GET a `pokemon/pikachu`
- imprime el codigo HTTP
- si la respuesta es correcta, muestra `name`, `height` y `weight`
- si la respuesta falla, imprime el cuerpo del error

Los casos de uso `uc_02` a `uc_06` ya existen como archivos, pero todavia solo muestran un mensaje de "no implementado".

## 3. Hallazgos de arquitectura

Se observa una separacion inicial razonable de responsabilidades:

- `settings.py` centraliza configuracion basica
- `pokeapi_client.py` encapsula la llamada HTTP
- `uc_01_test_connection.py` contiene el flujo del caso de uso
- `main.py` funciona como punto de entrada general y menu

Esto evita poner todo en un solo archivo y deja una base limpia para crecer.

## 4. Hallazgos sobre la ejecucion

El proyecto ya no depende de ejecutar cada caso de uso manualmente por separado. Ahora `src/main.py` concentra la entrada principal y permite:

- mostrar un menu
- seleccionar un caso de uso por numero
- ejecutar el modulo asociado
- volver al menu o salir con `0`

Ademas, cada caso de uso expone una funcion `main()`, lo que hace mas consistente la integracion con el menu.

## 5. Hallazgos tecnicos puntuales

- Se agrego la raiz del proyecto a `sys.path` para facilitar imports del tipo `src.*`.
- El cliente HTTP usa `requests` y timeout configurable.
- La URL base de PokeAPI esta centralizada en configuracion.
- El codigo actual todavia trabaja directamente con `requests.Response` dentro del caso de uso.

## 6. Limitaciones detectadas

- No hay manejo explicito de excepciones de red en `pokeapi_client.py`.
- No hay validacion de datos ni transformacion de respuesta en una capa de servicio.
- No existen pruebas automatizadas.
- No hay modelos de dominio ni DTOs.
- `services` y `utils` estan vacios, asi que la arquitectura proyectada aun no se materializa.

## 7. Riesgos si el proyecto crece sin ajustar la estructura

- Los casos de uso pueden empezar a mezclar logica de negocio, parsing y salida por consola.
- El cliente HTTP puede volverse demasiado generico o demasiado acoplado si se siguen agregando llamadas sin una capa intermedia.
- Mantener multiples flujos sera mas dificil si no se define una convencion clara para entradas, salidas y manejo de errores.

## 8. Siguientes pasos recomendables

1. Implementar `uc_02_get_pokemon_detail` con entrada de usuario desde consola.
2. Mover la logica de consulta y transformacion a `services`.
3. Agregar manejo de excepciones HTTP y de timeout.
4. Definir un formato comun de salida para los casos de uso.
5. Incorporar pruebas unitarias para cliente, servicios y casos de uso.
