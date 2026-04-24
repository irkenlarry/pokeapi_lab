# pokeapi_lab

Proyecto de laboratorio en Python para consumir y explorar la PokeAPI desde consola.

La idea de este repo fue ir construyendo casos de uso pequenos, con una separacion simple entre cliente HTTP, servicios, casos de uso, utilidades y pruebas. No es una app final; lo estoy usando como espacio de practica para organizar llamadas a una API externa sin meter toda la logica en un solo archivo.

## Que hace hoy

Actualmente el proyecto ya tiene estos flujos con comportamiento real:

- `UC 01`: probar conexion con PokeAPI usando `pikachu` como muestra fija
- `UC 02`: consultar el detalle de un Pokemon por nombre o ID
- `UC 07`: inspeccionar los campos de un endpoint y exportar un reporte `.log`

Tambien existen placeholders para `UC 03` a `UC 06`, pero esos todavia no tienen implementacion real.

## Estructura general

La organizacion actual del repo es esta:

- `src/config`
  Configuracion global como URL base y timeout.

- `src/clients`
  Cliente HTTP reutilizable para hablar con PokeAPI.

- `src/services`
  Logica de negocio y transformacion de respuestas.

- `src/use_case`
  Flujos que el usuario ejecuta desde el menu de consola.

- `src/utils`
  Helpers de salida, exportacion de archivos y excepciones propias.

- `tests`
  Pruebas unitarias del cliente, servicios y casos de uso.

- `docs`
  Notas tecnicas, hallazgos y memoria del avance.

- `planner`
  Planeacion por dias del laboratorio.

## Requisitos

- Python 3
- `requests`

Instalacion minima:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Ejecucion

Para abrir el menu principal:

```bash
python src/main.py
```

El menu actual muestra estas opciones:

1. Probar conexion con PokeAPI
2. Obtener detalle de un Pokemon
3. Listar pagina de Pokemon
4. Validar datos faltantes
5. Exportar resumen de Pokemon
6. Construir plan de cambios
7. Inspeccionar campos de un endpoint
0. Finalizar

## Pruebas

La suite actual se puede correr con:

```bash
python -m unittest discover -s tests -v
```

## Notas de estado

- La salida principal sigue siendo por consola.
- El proyecto usa errores propios para no depender directamente de mensajes crudos de `requests`.
- La carpeta `data/output` se usa para reportes generados.
- `species_service.py` y `evolution_service.py` existen, pero todavia no tienen logica.

## En que me enfoque

Lo que mas quise cuidar en esta vuelta fue:

- no acoplar `main.py` a la logica de negocio
- centralizar configuracion basica
- dar una salida comun en consola
- probar lo importante con unit tests
- dejar documentado el avance real y no una arquitectura idealizada
