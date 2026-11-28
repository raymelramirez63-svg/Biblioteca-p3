"""Catálogo de libros. Uso: python biblioteca.py --help."""
import argparse
import sqlite3
from contextlib import closing
from importlib import import_module
from pathlib import Path

from comun import ErrorCatalogo


def main():
    carpeta = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description="Administra tu catálogo de libros.")
    parser.add_argument("--db", default=carpeta / "biblioteca.sqlite3", help="Archivo SQLite")
    comandos = parser.add_subparsers(dest="comando", required=True)
    for archivo in sorted((carpeta / "comandos").glob("[a-z]*.py")):
        import_module(f"comandos.{archivo.stem}").registrar(comandos)
    args = parser.parse_args()
    try:
        with closing(sqlite3.connect(args.db)) as db, db:
            db.execute("""CREATE TABLE IF NOT EXISTS libros (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo TEXT NOT NULL, autor TEXT NOT NULL)""")
            args.accion(db, args)
    except (ErrorCatalogo, sqlite3.Error) as error:
        parser.exit(1, f"Error: {error}\n")


if __name__ == "__main__":
    main()
