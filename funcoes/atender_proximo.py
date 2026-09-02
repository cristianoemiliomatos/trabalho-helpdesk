from datetime import datetime

import estado


def atender_proximo():
    """Atende o primeiro chamado aberto da fila."""
    while estado.fila_espera:
        id_chamado = estado.fila_espera[0]
        chamado = estado.chamados_db.get(id_chamado)

        if chamado is None:
            estado.fila_espera.pop(0)
            print(f"Chamado {id_chamado} não existe e foi removido da fila.")
            continue

        if chamado.get("status") not in (estado.STATUS_ABERTO, estado.STATUS_PENDENTE, "aberto", "Pendente"):
            estado.fila_espera.pop(0)
            print(f"Chamado {id_chamado} não está aberto/pendente e foi removido da fila.")
            continue

        estado_anterior = (
            "atender",
            id_chamado,         
            chamado["status"],
            estado.fila_espera.copy(),
        )
        estado.stack_undo.append(estado_anterior)

        estado.fila_espera.pop(0)
        chamado["status"] = estado.STATUS_EM_ATENDIMENTO
        estado.historico_acoes.append((id_chamado, "chamado atendido", datetime.now()))
        print(f"Chamado {id_chamado} está em atendimento.")
        return True

    print("A fila está vazia.")
    return False
