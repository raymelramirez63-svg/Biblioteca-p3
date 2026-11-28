from comun import mostrar


def registrar(comandos):
    p = comandos.add_parser("listar", help="Ver todos los libros")
    p.set_defaults(accion=ejecutar)


def ejecutar(db, args):
    mostrar(db.execute("SELECT id, titulo, autor FROM libros ORDER BY titulo COLLATE NOCASE, id"))
