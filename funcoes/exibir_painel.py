import estado

def exibir_painel():
    print("==============================================")
    print("                PAINEL HELPDESK")
    print("==============================================")

    print(f"Chamados cadastrados: {len(estado.chamados_db)}")
    print(f"Chamados na fila: {len(estado.fila_espera)}")
    print(f"Categorias: {len(estado.categorias)}")
    print(f"Ações registradas: {len(estado.historico_acoes)}")
    print(f"Ações que podem ser desfeitas: {len(estado.stack_undo)}")

    print("==============================================")
