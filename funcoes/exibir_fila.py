from estado import chamados_db, fila_espera


def exibir_fila():
    if not fila_espera:
        print("A fila está vazia.")
        return

    print("Fila de espera:")
    for id_chamado in fila_espera:
        if id_chamado in chamados_db:
            print(id_chamado, "-", chamados_db[id_chamado].get("titulo", "Sem título"))
        else:
            print(id_chamado)
