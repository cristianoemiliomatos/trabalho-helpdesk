from estado import (
    chamados_db,
    categorias,
    fila_espera,
    historico_acoes,
    stack_undo
)

def exibir_painel():
    print("==============================================")
    print("                PAINEL HELPDESK")
    print("==============================================")

    print(f"Chamados Cadastrados: {len(chamados_db)}")
    print(f"Chamados Na Fila: {len(fila_espera)}")
    print(f"Categorias: {len(categorias)}")
    print(f"Acoes Registradas: {len(historico_acoes)}")

    print("==============================================")
exibir_painel()