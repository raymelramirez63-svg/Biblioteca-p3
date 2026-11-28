from comun import texto


def registrar(comandos):
    p = comandos.add_parser("crear", help="Registrar un libro")
    p.add_argument("titulo", type=texto)
    p.add_argument("autor", type=texto)
    p.set_defaults(accion=ejecutar)


def ejecutar(db, args):
    cursor = db.execute("INSERT INTO libros(titulo, autor) VALUES (?, ?)", (args.titulo, args.autor))
    print(f"Libro registrado con ID {cursor.lastrowid}.")
