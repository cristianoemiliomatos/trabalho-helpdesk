from datetime import datetime

from estado import chamados_db, historico_acoes, stack_undo


def mudar_status(id_chamado, novo_status):
    if id_chamado not in chamados_db:
        print("Chamado não encontrado.")
        return

    status_anterior = chamados_db[id_chamado]["status"]
    stack_undo.append(("status", id_chamado, status_anterior))

    chamados_db[id_chamado]["status"] = novo_status
    historico_acoes.append((id_chamado, "status alterado para " + novo_status, datetime.now()))
    print(f"Chamado {id_chamado} agora está: {novo_status}")
