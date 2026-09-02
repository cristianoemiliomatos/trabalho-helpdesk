from estado import chamados_db, fila_espera, historico_acoes


def criar_chamado(id_chamado, cliente, categoria):
    if id_chamado in chamados_db:
        print("\nEsse ID já está cadastrado! ")
        return

    chamados_db[id_chamado] = {
        "id": id_chamado,
        "cliente": cliente,
        "categoria": categoria,
        "status": "Pendente",
    }

    fila_espera.append(id_chamado)

    historico_acoes.append(("CRIAR", id_chamado))

    print("\nChamado criado com sucesso!")
