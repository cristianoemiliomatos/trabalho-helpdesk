import estado


def rodar_testes():
    """Faz uma verificação simples da consistência dos dados atuais."""
    tipos_corretos = (
        isinstance(estado.chamados_db, dict)
        and isinstance(estado.categorias, (set, list))
        and isinstance(estado.fila_espera, list)
        and isinstance(estado.historico_acoes, list)
        and isinstance(estado.stack_undo, list)
    )
    fila_valida = all(id_chamado in estado.chamados_db for id_chamado in estado.fila_espera)

    if tipos_corretos and fila_valida:
        print("Dados verificados com sucesso.")
        return True

    print("Há dados inconsistentes no sistema.")
    return False
