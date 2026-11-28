from comun import mostrar, texto


def registrar(comandos):
    p = comandos.add_parser("buscar", help="Buscar por título o autor")
    p.add_argument("consulta", type=texto)
    p.set_defaults(accion=ejecutar)


def ejecutar(db, args):
    consulta = args.consulta.casefold()
    filas = db.execute("SELECT id, titulo, autor FROM libros ORDER BY titulo COLLATE NOCASE, id")
    mostrar(fila for fila in filas if any(consulta in campo.casefold() for campo in fila[1:]))
