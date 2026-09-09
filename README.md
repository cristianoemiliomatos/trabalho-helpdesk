# 🎫 Sistema de Help Desk (CLI)

Um sistema de gerenciamento de chamados de suporte técnico em linha de comando (CLI), desenvolvido em **Python**, focado na aplicação prática de **estruturas de dados fundamentais** (Tabelas Hash/Dicionários, Filas FIFO, Pilhas LIFO e Listas de Histórico) e organização modular de código.

---

## 📌 Sumário

- [Sobre o Projeto](#-sobre-o-projeto)
- [Estruturas de Dados Aplicadas](#-estruturas-de-dados-aplicadas)
- [Funcionalidades](#-funcionalidades)
- [Estrutura do Projeto](#-estrutura-do-projeto)
- [Como Executar](#-como-executar)
- [Exemplo de Uso](#-exemplo-de-uso)

---

## 📖 Sobre o Projeto

O **Sistema de Help Desk** foi projetado para simular o fluxo de atendimento de uma central de suporte técnico:
1. Um cliente abre um chamado informando ID, nome/identificação e categoria do problema.
2. O chamado entra automaticamente na **fila de espera** (FIFO).
3. Os atendentes processam os chamados na ordem de chegada.
4. É possível atualizar status, auditar histórico de ações e **desfazer (undo)** a última ação realizada através de uma pilha.

---

## 🧠 Estruturas de Dados Aplicadas

| Estrutura | Implementação em Python | Variável no `estado.py` | Propósito / Aplicação |
| :--- | :--- | :--- | :--- |
| **Tabela Hash / Dicionário** | `dict` | `chamados_db` | Busca, inserção e consulta de chamados por ID em tempo constante $O(1)$. |
| **Fila (Queue - FIFO)** | `list` (`append` / `pop(0)`) | `fila_espera` | Controle de ordem de atendimento (*First-In, First-Out*). |
| **Pilha (Stack - LIFO)** | `list` (`append` / `pop()`) | `stack_undo` | Histórico reversível para operação de desfazer última ação (*Last-In, First-Out*). |
| **Lista Sequencial** | `list` | `historico_acoes` | Registro cronológico e auditoria de eventos executados no sistema. |
| **Lista / Conjunto** | `list` | `categorias` | Gerenciamento de categorias de suporte cadastradas. |

---

## 🚀 Funcionalidades

O sistema conta com um menu interativo com as seguintes opções:

1. **Criar chamado**: Cadastra um novo chamado (`ID`, `Cliente`, `Categoria`) com status inicial `Pendente`/`aberto` e adiciona-o ao final da fila de espera.
2. **Listar chamados**: Exibe todos os chamados salvos na base com seus dados detalhados.
3. **Exibir painel**: Dashboard com métricas gerais (quantidade de chamados cadastrados, chamados na fila, categorias ativas, ações registradas e ações reversíveis).
4. **Exibir fila**: Mostra a lista ordenada de chamados aguardando atendimento.
5. **Atender próximo**: Pega o primeiro chamado disponível na fila e muda seu status para `em atendimento` (registrando o estado anterior na pilha de Undo).
6. **Mudar status**: Permite atualizar o status de um chamado (`aberto`, `Pendente`, `em atendimento`, `fechado`), mantendo a fila sincronizada e registrando a alteração no histórico e na pilha de Undo.
7. **Adicionar categoria**: Cadastra novas categorias de atendimento (evitando duplicidades).
8. **Exibir histórico**: Mostra o log completo de todas as ações executadas no sistema com data e hora.
9. **Desfazer última ação (Undo)**: Restaura o estado anterior do chamado e da fila de espera a partir da pilha `stack_undo`.
10. **Verificar dados**: Executa verificações de integridade e consistência entre as estruturas de dados.
0. **Sair**: Encerra a aplicação.

---

## 📂 Estrutura do Projeto

```text
trabalho-helpdesk/
├── main.py                     # Ponto de entrada da aplicação
├── painel.py                   # Interface do menu de linha de comando (CLI)
├── estado.py                   # Estado global e estruturas de dados em memória
├── operacoes.py                # Operações complementares de cadastro
└── funcoes/                    # Módulos com a lógica desacoplada de cada ação
    ├── __init__.py             # Exportação das funções do pacote
    ├── criar_chamado.py        # Criação e enfileiramento de chamados
    ├── listar_chamados.py      # Listagem completa de chamados
    ├── exibir_painel.py        # Métricas gerais do sistema
    ├── exibir_fila.py          # Visualização da fila FIFO
    ├── atender_proximo.py      # Atendimento do próximo chamado da fila
    ├── mudar_status.py         # Alteração de status e sincronização da fila
    ├── desfazer_ultima_acao.py # Lógica de Undo via pilha LIFO
    ├── adicionar_categoria.py  # Inclusão de novas categorias
    ├── validar_categoria.py    # Validação de existência de categoria
    ├── exibir_historico.py     # Log cronológico de ações
    └── rodar_testes.py         # Verificação de integridade dos dados
```

---

## 🛠️ Como Executar

### Pré-requisitos
- **Python 3.8+** instalado.
- Não há necessidade de instalar bibliotecas externas (utiliza apenas a biblioteca padrão do Python).

### Passo a Passo

1. Abra o terminal e navegue até a pasta do projeto:
   ```bash
   cd trabalho-helpdesk
   ```

2. Execute o arquivo principal:
   ```bash
   python3 main.py
   ```
   *(Ou `python main.py`, dependendo do seu sistema operacional).*

---

## 💻 Exemplo de Uso

Ao iniciar o programa, você verá o menu principal:

```text
1 - Criar chamado
2 - Listar chamados
3 - Exibir painel
4 - Exibir fila
5 - Atender próximo
6 - Mudar status
7 - Adicionar categoria
8 - Exibir histórico
9 - Desfazer última ação
10 - Verificar dados
0 - Sair
Escolha uma opção:
```

### Exemplo de fluxo básico:
1. Pressione `1` para criar chamados (ex: ID `101`, Cliente `Maria`, Categoria `Rede`).
2. Pressione `4` para consultar a fila de espera.
3. Pressione `5` para atender o próximo da fila.
4. Pressione `9` caso queira desfazer o atendimento.
5. Pressione `3` para acompanhar as estatísticas consolidadas no painel.
