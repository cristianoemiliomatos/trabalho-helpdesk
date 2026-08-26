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

def exibir_historico():
    print("\n============================================")
    print("               HISTORICO DE ACOES")
    print("============================================")

    if not historico_acoes:
        print("Nenhuma Acao Registrada!")
    else:
        for acao in historico_acoes:
            print(f"-{acao}")

    print("============================================")

def rodar_testes():
    assert isinstance(chamados_db,list)
    assert isinstance(categorias,list)
    assert isinstance(fila_espera,list)
    assert isinstance(historico_acoes,list)
    assert isinstance(stack_undo,list)
#isinstance pergunta se um valor pertence a um tipo determinado, assert garante que a condicao e verdadeira

    print("Testes realizados com sucesso brother!")

def executar_painel():
    rodar_testes()
    exibir_painel()
    exibir_historico()

#fiz isso pra deixar a main mais organizada, com isso a main nao precisa saber como o painel funciona, so executa

