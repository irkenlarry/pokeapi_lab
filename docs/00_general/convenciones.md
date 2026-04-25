# Convenciones del proyecto

## 1. Convencion de estructura

Estoy trabajando con esta separacion:

- `config` para valores globales
- `clients` para comunicacion externa
- `models` para contratos tipados compartidos
- `services` para reglas y transformacion
- `use_case` para flujos ejecutables
- `utils` para helpers y utilidades transversales
- `tests` para pruebas unitarias

La idea es que el menu no resuelva logica de negocio y que los casos de uso no hagan llamadas HTTP directas si ya existe un servicio que lo pueda encapsular.

## 2. Convencion de casos de uso

Cada archivo dentro de `src/use_case` debe exponer una funcion:

```python
main()
```

Con eso `src/main.py` puede importar y ejecutar cualquier caso de uso desde el menu sin conocer detalles internos.

## 3. Convencion de nombres

Estoy siguiendo esta forma:

- `uc_01_*`, `uc_02_*`, etc. para casos de uso
- `*_service.py` para servicios
- `*_client.py` para cliente de infraestructura
- `test_*.py` para archivos de prueba

No es una norma universal, pero aqui me sirve para ubicar rapido que hace cada archivo.

## 4. Convencion de salida en consola

Cuando un caso de uso ya esta implementado, intento que use `print_use_case_result(...)` para mantener un formato parecido:

```text
=== Titulo ===
Estado: OK o ERROR
Mensaje: ...
Campo: valor
```

Eso reduce la salida improvisada y hace mas facil probarla.

Cuando un caso de uso sigue sin implementarse, prefiero que el menu lo marque como pendiente antes de dejarlo verse igual que uno ya operativo.

## 5. Convencion de errores

No quiero que `use_case` conozca errores crudos de `requests`, asi que prefiero mapearlos a excepciones propias como:

- `PokeApiTimeoutError`
- `PokeApiClientError`
- `PokemonValidationError`
- `PokemonNotFoundError`
- `ApiInspectionValidationError`

## 6. Convencion de documentacion

La documentacion en `docs/` la estoy escribiendo como bitacora tecnica:

- que hice
- que descubri
- que limite sigue abierta
- que siguiente paso veo natural

No quiero escribir documentos como si el proyecto ya estuviera terminado cuando no es asi.

## 7. Convencion de contratos

Mientras el proyecto fue chico me alcance con `dict`, pero ya empece a mover algunos datos a contratos tipados compartidos cuando cruzan varias capas.

Por ahora eso ya aparece en `src/models/contracts.py` con ejemplos como:

- `PokemonDetail`
- `ApiFieldInspectionReport`

La idea es no repetir claves a mano en servicio, caso de uso y exportacion todo el tiempo.

## 8. Convencion de ejecucion

Para ejecutar el proyecto prefiero:

```bash
python -m src.main
```

Con eso ya no necesito tocar `sys.path` a mano dentro del codigo para que funcionen los imports.

## 9. Convencion de pruebas

Intento cubrir primero:

- comportamiento esperado
- errores esperados
- transformaciones de datos
- puntos donde se podria romper el flujo entre capas

Por ahora estoy usando `unittest`, mocks y pruebas pequenas en lugar de una suite de integracion grande.
