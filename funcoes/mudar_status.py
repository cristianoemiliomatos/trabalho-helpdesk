from datetime import datetime

import estado


def mudar_status(id_chamado, novo_status):
    """Altera o status e mantém a fila de espera coerente."""
    id_chamado = str(id_chamado).strip()
    novo_status = str(novo_status).strip().lower()

    if id_chamado not in estado.chamados_db:
        print("Chamado não encontrado.")
        return False

    if novo_status not in estado.STATUS_VALIDOS:
        print("Status inválido. Use: " + ", ".join(estado.STATUS_VALIDOS) + ".")
        return False

    chamado = estado.chamados_db[id_chamado]
    if "status" not in chamado:
        print("Chamado com dados incompletos.")
        return False

    status_anterior = chamado["status"]
    if status_anterior == novo_status:
        print(f"Chamado {id_chamado} já está com esse status.")
        return False

    estado_anterior = (
        "status",
        id_chamado,
        status_anterior,
        estado.fila_espera.copy(),
    )

    chamado["status"] = novo_status

    if novo_status == estado.STATUS_ABERTO:
        if id_chamado not in estado.fila_espera:
            estado.fila_espera.append(id_chamado)
    else:
        while id_chamado in estado.fila_espera:
            estado.fila_espera.remove(id_chamado)

    estado.stack_undo.append(estado_anterior)
    estado.historico_acoes.append(
        (id_chamado, "status alterado para " + novo_status, datetime.now())
    )
    print(f"Chamado {id_chamado} agora está: {novo_status}")
    return True
