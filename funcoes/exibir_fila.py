import estado


def exibir_fila():
    if not estado.fila_espera:
        print("A fila está vazia.")
        return

    print("Fila de espera:")
    for posicao, id_chamado in enumerate(estado.fila_espera, start=1):
        chamado = estado.chamados_db.get(id_chamado)
        if chamado:
            nome = chamado.get("cliente") or chamado.get("titulo", "Sem título/cliente")
            categoria = chamado.get("categoria", "Sem categoria")
            print(f"{posicao}. {id_chamado} - {nome} ({categoria})")
        else:
            print(f"{posicao}. {id_chamado} - chamado não encontrado")
