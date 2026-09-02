from estado import categorias


def validar_categoria(categoria):
    if categoria in categorias:
        return True

    return False
