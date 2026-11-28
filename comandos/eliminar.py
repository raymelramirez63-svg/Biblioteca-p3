from comun import ErrorCatalogo


def registrar(comandos):
    p = comandos.add_parser("eliminar", help="Borrar un libro")
    p.add_argument("id", type=int)
    p.set_defaults(accion=ejecutar)


def ejecutar(db, args):
    cursor = db.execute("DELETE FROM libros WHERE id=?", (args.id,))
    if cursor.rowcount == 0:
        raise ErrorCatalogo(f"No existe un libro con ID {args.id}.")
    print("Libro eliminado.")
