from comun import ErrorCatalogo, texto


def registrar(comandos):
    p = comandos.add_parser("editar", help="Modificar un libro")
    p.add_argument("id", type=int)
    p.add_argument("--titulo", type=texto)
    p.add_argument("--autor", type=texto)
    p.set_defaults(accion=ejecutar)


def ejecutar(db, args):
    if args.titulo is None and args.autor is None:
        raise ErrorCatalogo("Indica --titulo o --autor.")
    cursor = db.execute("""UPDATE libros SET titulo=COALESCE(?, titulo),
                         autor=COALESCE(?, autor) WHERE id=?""", (args.titulo, args.autor, args.id))
    if cursor.rowcount == 0:
        raise ErrorCatalogo(f"No existe un libro con ID {args.id}.")
    print("Libro actualizado.")
