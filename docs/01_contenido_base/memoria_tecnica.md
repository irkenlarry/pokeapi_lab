# Memoria tecnica

## 1. Descripcion general

`pokeapi_lab` es un proyecto en Python orientado a consumir la PokeAPI mediante casos de uso separados. La implementacion actual ya no es solo una base vacia: ya tiene un punto de entrada funcional, un cliente HTTP reutilizable, una capa de servicios inicial, manejo de errores propio y pruebas unitarias.

El proyecto esta pensado para ejecutarse desde consola y, por ahora, el punto de entrada principal es `src/main.py`.

## 2. Estructura actual del codigo

La organizacion actual del proyecto, tomando como base `src` y carpetas relacionadas, es la siguiente:

- `src/config`
  Contiene configuracion global reutilizable.

- `src/clients`
  Contiene clientes de infraestructura para comunicarse con servicios externos.

- `src/use_case`
  Contiene los flujos o acciones de negocio que el usuario puede ejecutar.

- `src/services`
  Contiene logica de negocio reutilizable. Aqui ya se encuentra `pokemon_service.py`.

- `src/utils`
  Contiene utilidades compartidas. Aqui ya existen helpers de salida y excepciones propias.

- `tests`
  Contiene pruebas unitarias para cliente, servicios y casos de uso.

## 3. Punto de entrada

El archivo `src/main.py` funciona como menu principal del proyecto.

Responsabilidades actuales:

- asegurar que la raiz del proyecto este disponible para imports `src.*`
- definir las opciones disponibles del menu
- mostrar opciones al usuario
- leer la seleccion desde consola
- resolver que modulo corresponde a la opcion elegida
- importar ese modulo en tiempo de ejecucion
- invocar su funcion `main()`

La seleccion de casos de uso se resuelve con un diccionario llamado `MENU_OPTIONS`, donde:

- la clave representa la opcion escrita por el usuario
- el primer valor de la tupla es la etiqueta visible
- el segundo valor de la tupla es el path del modulo a importar

Ejemplo:

```python
"1": ("Probar conexion con PokeAPI", "src.use_case.uc_01_test_connection")
```

Esta decision permite que cada caso de uso se ejecute desde el menu sin que `main.py` tenga que conocer su implementacion interna.

## 4. Configuracion

El archivo `src/config/settings.py` centraliza dos valores:

- `POKEAPI_BASE_URL`
- `REQUEST_TIMEOUT`

Esto permite modificar la base URL o el tiempo de espera sin tocar los casos de uso ni el cliente HTTP.

## 5. Cliente HTTP

El archivo `src/clients/pokeapi_client.py` define actualmente una funcion:

```python
get(endpoint: str) -> requests.Response
```

Responsabilidades actuales del cliente:

- normalizar el endpoint recibido quitando `/` inicial si existe
- construir la URL completa combinando base URL + endpoint
- ejecutar `requests.get(...)`
- devolver la respuesta HTTP cruda
- traducir errores de infraestructura a excepciones propias del proyecto

Actualmente el cliente ya maneja:

- `PokeApiTimeoutError`
- `PokeApiClientError`

Con eso los `use_case` y `services` no quedan acoplados directamente a las excepciones de `requests`.

## 6. Capa de servicios

El archivo `src/services/pokemon_service.py` ya concentra la logica principal de lectura Pokemon.

Funciones actuales:

- `test_connection()`
- `get_pokemon_detail(name_or_id: str)`

Responsabilidades actuales del servicio:

- normalizar la entrada del usuario
- validar que no venga vacia
- consultar el endpoint correspondiente
- interpretar estados HTTP relevantes
- transformar el JSON crudo a un diccionario mas pequeno y util para consola

La estructura de salida que manejo por ahora es:

```python
{
    "name": ...,
    "height": ...,
    "weight": ...,
    "base_experience": ...,
    "types": [...],
}
```

## 7. Casos de uso implementados

Actualmente hay dos casos de uso con comportamiento real:

- `src/use_case/uc_01_test_connection.py`
- `src/use_case/uc_02_get_pokemon_detail.py`

### `uc_01_test_connection.py`

Su flujo es el siguiente:

1. Invoca `test_connection()`.
2. Reutiliza internamente la lectura de `pikachu` como prueba fija.
3. Si ocurre un error esperado, imprime salida comun en estado `ERROR`.
4. Si todo sale bien, imprime salida comun en estado `OK`.

Este caso de uso sirve como prueba basica de conexion e integracion con la PokeAPI.

### `uc_02_get_pokemon_detail.py`

Su flujo es el siguiente:

1. Pide al usuario un nombre o ID desde consola.
2. Invoca `get_pokemon_detail(...)`.
3. Si hay error esperado, imprime salida comun en `ERROR`.
4. Si la consulta es correcta, muestra nombre, altura, peso, experiencia base y tipos.

Este ya representa una consulta real y no solo una prueba de conectividad.

## 8. Casos de uso preparados pero no implementados

Ya existen los siguientes archivos como placeholders:

- `uc_03_list_pokemon_page.py`
- `uc_04_validate_missing_data.py`
- `uc_05_export_pokemon_summary.py`
- `uc_06_build_change_plan.py`

Para mantener coherencia con el estado actual del proyecto, aqui ya solo siguen pendientes:

- `uc_03_list_pokemon_page.py`
- `uc_04_validate_missing_data.py`
- `uc_05_export_pokemon_summary.py`
- `uc_06_build_change_plan.py`

Todos exponen una funcion `main()` para mantener una interfaz uniforme con el menu principal, aunque todavia no contienen logica de negocio real.

## 9. Validaciones y manejo de errores

En `src/utils/exceptions.py` ya existe una jerarquia inicial de errores:

- `PokeApiError`
- `PokeApiTimeoutError`
- `PokeApiClientError`
- `PokemonServiceError`
- `PokemonValidationError`
- `PokemonNotFoundError`

La idea actual es:

- el cliente encapsula errores de infraestructura
- el servicio decide que hacer con entradas invalidas y estados HTTP relevantes
- el caso de uso captura errores esperados y muestra salida entendible en consola

## 10. Formato comun de salida

En `src/utils/helpers.py` deje una funcion compartida:

```python
print_use_case_result(...)
```

Con eso `uc_01` y `uc_02` ya muestran resultados con una estructura parecida:

- titulo del caso de uso
- estado (`OK` o `ERROR`)
- mensaje
- detalles adicionales si existen

Esto me sirve para no improvisar mensajes distintos en cada flujo.

## 11. Pruebas unitarias

Ya existe una base de pruebas en `tests/`:

- `test_pokeapi_client.py`
- `test_pokemon_service.py`
- `test_use_cases.py`

Actualmente cubren:

- armado de URL y timeout en cliente
- transformacion y validacion en servicio
- errores esperados
- salida de `uc_01` y `uc_02`

Esta parte es importante porque ya no dependo solo de probar manualmente desde consola.

## 12. Decision de diseno actual

La convencion actual quedo asi:

- cada caso de uso debe exponer `main()`
- `main.py` solo orquesta y despacha
- el acceso a la API no se hace directo desde el menu
- los casos de uso delegan en `services`
- el cliente HTTP queda separado en `clients`
- los errores del proyecto ya tienen nombres propios

Esta decision tiene varias ventajas:

- reduce acoplamiento entre menu y logica de negocio
- permite ejecutar un caso de uso en aislamiento
- facilita que cada modulo crezca sin romper el entrypoint general
- hace mas facil probar por capas

## 13. Deuda tecnica actual

La base actual funciona, pero todavia tiene varias piezas pendientes:

- implementar `uc_03`, `uc_04`, `uc_05` y `uc_06`
- ampliar la capa de servicios
- definir si seguire con `dict` o creare modelos mas formales
- agregar pruebas mas completas del menu principal
- incorporar pruebas de integracion contra la API real
- exportacion de resultados
- posibles reintentos o logging

Varias de las deudas base ya quedaron parcialmente atendidas, especialmente servicios, validacion inicial, estandarizacion de salida y pruebas unitarias.

## 14. Conclusion

El estado actual del proyecto ya puede considerarse una base funcional mas seria que la inicial. Ya existe:

- un menu principal operativo
- una convencion clara para ejecutar casos de uso
- un cliente HTTP reutilizable
- una capa de servicios inicial
- dos casos de uso funcionales
- manejo de errores propio
- pruebas unitarias base

El siguiente paso natural es seguir implementando los demas casos de uso apoyandome en la estructura ya definida, especialmente reutilizando `services`, manteniendo salida comun y ampliando la cobertura de pruebas.
