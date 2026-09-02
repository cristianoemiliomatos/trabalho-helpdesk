from datetime import datetime

import estado


def desfazer_ultima_acao():
    if not estado.stack_undo:
        print("Não há ação para desfazer.")
        return False

    estado_anterior = estado.stack_undo[-1]
    if len(estado_anterior) != 4 or estado_anterior[0] not in {"status", "atender"}:
        print("A última ação não pode ser desfeita.")
        return False

    _, id_chamado, status_anterior, fila_anterior = estado_anterior
    if id_chamado not in estado.chamados_db:
        print("Não é possível desfazer: chamado não encontrado.")
        return False

    estado.stack_undo.pop()
    estado.chamados_db[id_chamado]["status"] = status_anterior
    estado.fila_espera.clear()
    estado.fila_espera.extend(fila_anterior)
    estado.historico_acoes.append((id_chamado, "ação desfeita", datetime.now()))

    if estado_anterior[0] == "status":
        print(f"Status do chamado {id_chamado} restaurado.")
    else:
        print(f"Atendimento do chamado {id_chamado} desfeito.")

    return True
