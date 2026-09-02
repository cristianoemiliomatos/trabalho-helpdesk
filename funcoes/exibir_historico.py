import estado


def exibir_historico():
    print("\n============================================")
    print("               HISTÓRICO DE AÇÕES")
    print("============================================")

    if not estado.historico_acoes:
        print("Nenhuma ação registrada.")
    else:
        for item in estado.historico_acoes:
            if isinstance(item, (list, tuple)):
                if len(item) == 3:
                    id_chamado, descricao, data = item
                    horario = data.strftime("%d/%m/%Y %H:%M:%S") if hasattr(data, "strftime") else str(data)
                    print(f"- {horario} | chamado {id_chamado}: {descricao}")
                elif len(item) == 2:
                    acao, id_chamado = item
                    print(f"- Ação: {acao} | chamado: {id_chamado}")
                else:
                    print(f"- {item}")
            else:
                print(f"- {item}")

    print("============================================")
