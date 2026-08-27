from datetime import datetime

from estado import chamados_db, fila_espera, historico_acoes, stack_undo


def atender_proximo():
    if not fila_espera:
        print("A fila está vazia.")
        return

    id_chamado = fila_espera[0]

    if id_chamado not in chamados_db:
        print("Chamado não encontrado.")
        return

    estado_anterior = (
        "atender",
        id_chamado,
        chamados_db[id_chamado]["status"],
        fila_espera.copy(),
    )
    stack_undo.append(estado_anterior)

    fila_espera.pop(0)
    chamados_db[id_chamado]["status"] = "em atendimento"
    historico_acoes.append((id_chamado, "atendido", datetime.now()))
    print(f"Chamado {id_chamado} está em atendimento.")
