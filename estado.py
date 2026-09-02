"""Dados mantidos pelo Help Desk enquanto o programa está aberto."""

STATUS_ABERTO = "aberto"
STATUS_PENDENTE = "Pendente"
STATUS_EM_ATENDIMENTO = "em atendimento"
STATUS_FECHADO = "fechado"
STATUS_VALIDOS = (STATUS_ABERTO, STATUS_PENDENTE, STATUS_EM_ATENDIMENTO, STATUS_FECHADO)

# Cada chamado terá: id, cliente, categoria e status.
chamados_db = {}
categorias = []
fila_espera = []
historico_acoes = []
stack_undo = []
