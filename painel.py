import estado
from funcoes.adicionar_categoria import adicionar_categoria
from funcoes.atender_proximo import atender_proximo
from funcoes.criar_chamado import criar_chamado
from funcoes.desfazer_ultima_acao import desfazer_ultima_acao
from funcoes.exibir_fila import exibir_fila
from funcoes.exibir_historico import exibir_historico
from funcoes.exibir_painel import exibir_painel
from funcoes.listar_chamados import listar_chamados
from funcoes.mudar_status import mudar_status
from funcoes.rodar_testes import rodar_testes


def exibir_menu():
    print("\n1 - Criar chamado")
    print("2 - Listar chamados")
    print("3 - Exibir painel")
    print("4 - Exibir fila")
    print("5 - Atender próximo")
    print("6 - Mudar status")
    print("7 - Adicionar categoria")
    print("8 - Exibir histórico")
    print("9 - Desfazer última ação")
    print("10 - Verificar dados")
    print("0 - Sair")


def executar_painel():
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            id_chamado = input("ID do chamado: ")
            cliente = input("Cliente: ")
            categoria = input("Categoria: ")
            criar_chamado(id_chamado, cliente, categoria)
        elif opcao == "2":
            listar_chamados()
        elif opcao == "3":
            exibir_painel()
        elif opcao == "4":
            exibir_fila()
        elif opcao == "5":
            atender_proximo()
        elif opcao == "6":
            id_chamado = input("ID do chamado: ")
            print("Status disponíveis: " + ", ".join(estado.STATUS_VALIDOS))
            novo_status = input("Novo status: ")
            mudar_status(id_chamado, novo_status)
        elif opcao == "7":
            categoria = input("Nome da categoria: ")
            adicionar_categoria(categoria)
        elif opcao == "8":
            exibir_historico()
        elif opcao == "9":
            desfazer_ultima_acao()
        elif opcao == "10":
            rodar_testes()
        elif opcao == "0":
            print("Programa encerrado.")
            break
        else:
            print("Opção inválida.")
