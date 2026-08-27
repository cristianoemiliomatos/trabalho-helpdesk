from datetime import datetime

from estado import chamados_db, fila_espera, historico_acoes, stack_undo


def desfazer_ultima_acao():
    if not stack_undo:
        print("Não há ação para desfazer.")
        return

    estado_anterior = stack_undo.pop()

    if estado_anterior[0] == "status":
        id_chamado = estado_anterior[1]
        chamados_db[id_chamado]["status"] = estado_anterior[2]
        historico_acoes.append((id_chamado, "desfazer", datetime.now()))
        print(f"Status do chamado {id_chamado} restaurado.")

    elif estado_anterior[0] == "atender":
        id_chamado = estado_anterior[1]
        fila_anterior = estado_anterior[3]
        fila_espera.clear()
        fila_espera.extend(fila_anterior)
        chamados_db[id_chamado]["status"] = estado_anterior[2]
        historico_acoes.append((id_chamado, "desfazer", datetime.now()))
        print(f"Atendimento do chamado {id_chamado} desfeito.")
