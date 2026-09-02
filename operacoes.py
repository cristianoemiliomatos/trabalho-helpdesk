from datetime import datetime

import estado


def cadastrar_chamado(id_chamado, titulo, categoria):
    """Cadastra um chamado aberto e o coloca no fim da fila."""
    id_chamado = str(id_chamado).strip()
    titulo = str(titulo).strip()
    categoria = str(categoria).strip()

    if not id_chamado or not titulo or not categoria:
        print("ID, título e categoria são obrigatórios.")
        return False

    if id_chamado in estado.chamados_db:
        print("Já existe um chamado com esse ID.")
        return False

    estado.chamados_db[id_chamado] = {
        "titulo": titulo,
        "categoria": categoria,
        "status": estado.STATUS_ABERTO,
    }
    if isinstance(estado.categorias, set):
        estado.categorias.add(categoria)
    elif categoria not in estado.categorias:
        estado.categorias.append(categoria)
    estado.fila_espera.append(id_chamado)
    estado.historico_acoes.append((id_chamado, "chamado cadastrado", datetime.now()))

    print(f"Chamado {id_chamado} cadastrado e colocado na fila.")
    return True
