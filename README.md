# Biblioteca personal

Catálogo de consola escrito en Python 3.8 o posterior. Guarda los libros en SQLite y funciona con la biblioteca estándar.

Desde la carpeta del proyecto, ejecuta `python biblioteca.py --help`. En Windows también puedes usar `py` en lugar de `python`.

## Recorrido de prueba

```text
python biblioteca.py crear "La tregua" "Mario Benedetti"
python biblioteca.py listar
python biblioteca.py buscar "Benedetti"
python biblioteca.py editar 1 --titulo "La tregua (edición de bolsillo)"
python biblioteca.py eliminar 1
python biblioteca.py listar
```

Usa el identificador que devuelva el primer comando. Puedes cambiar el autor con `editar ID --autor "Nuevo autor"`. Eliminar borra el libro indicado. Para probar con una base separada, añade `--db prueba.sqlite3` antes del comando.

## Ramas para la práctica

| Rama de trabajo | Función |
| --- | --- |
| feature/crear | Registrar un libro |
| feature/listar | Leer el catálogo ordenado por título |
| feature/editar | Cambiar el título o el autor |
| feature/eliminar | Borrar por identificador |
| feature/buscar | Buscar por título o autor |

La práctica pide revisar cada rama en tres destinos, en orden: `dev`, `qa` y `main`. En QA se puede repetir el recorrido con una base de prueba. El historial de pull requests de GitHub permite comprobar cada integración.
