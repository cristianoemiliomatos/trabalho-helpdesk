from estado import categorias


def adicionar_categoria(categoria):
    if categoria in categorias:
        print("\nEssa categoria já existe.")
        return

    categorias.append(categoria)

    print("\nCategoria adicionada com sucesso! ")
