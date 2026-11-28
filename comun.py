import argparse


class ErrorCatalogo(Exception):
    pass


def texto(valor):
    valor = valor.strip()
    if not valor:
        raise argparse.ArgumentTypeError("Escribe un texto que contenga al menos un carácter.")
    return valor


def mostrar(filas):
    encontrados = False
    for identificador, titulo, autor in filas:
        print(f"[{identificador}] {titulo} — {autor}")
        encontrados = True
    if not encontrados:
        print("No se encontraron libros.")
