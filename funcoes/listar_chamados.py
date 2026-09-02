from estado import chamados_db


def listar_chamados():
    print("\n--- CHAMADOS CADASTRADOS ---")

    if len(chamados_db) == 0:
        print("\nNenhum chamado cadastrado.")
        return

    for chamado in chamados_db.values():
        print(f"\nID: {chamado['id']}")
        print(f"Cliente: {chamado['cliente']}")
        print(f"Categoria: {chamado['categoria']}")
        print(f"Status: {chamado['status']}")
