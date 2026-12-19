"""
==============================================================================
SENAI-SP · FUNDAMENTOS DE PROGRAMAÇÃO PYTHON
AULA 06 · EXERCÍCIO 03 — SITUAÇÃO DE APRENDIZAGEM 06 (SA6 — PROJETO INTEGRADOR)
SISTEMA INTEGRADO DE ORDENS DE SERVIÇO (OS) HOSPITALAR
==============================================================================
Contextualização:
Uma assistência técnica de equipamentos biomédicos precisa de um sistema de OS
em terminal que nunca trave, mesmo quando o operador digitar letras no lugar
de números.

ESCOLHA O NÍVEL DE ENTREGA DA EQUIPE (2 a 3 pessoas):
------------------------------------------------------------------------------
🟢 PERFIL INICIANTE (Núcleo Funcional):
   - Defina a função calcular_total_os(custo_pecas, horas_servico, valor_hora=120.0).
   - Defina ler_numero(mensagem) usando while True e try/except ValueError.
   - Cadastre 1 OS em um dicionário com cliente, equipamento, horas e total.

🟡 PERFIL INTERMEDIÁRIO (Entrega Padrão — Menu Completo):
   - Crie uma lista 'ordens = []' e um menu interativo com while:
     [1] Cadastrar OS  [2] Listar todas as OS  [0] Sair
   - Na opção [1], leia os dados com ler_numero(), crie o dicionário da OS e
     adicione à lista com .append().
   - Na opção [2], percorra a lista com for imprimindo cada OS formatada.

🔴 PERFIL AVANÇADO (Persistência em Arquivo .TXT + Docstrings):
   - Adicione a opção [3] Gravar resumo em 'relatorio_os.txt' usando
     with open("relatorio_os.txt", "w", encoding="utf-8").
   - Documente suas funções com docstrings e adicione busca por cliente!
==============================================================================
"""

# ==============================================================================
# ESCREVA SEU PROJETO INTEGRADOR ABAIXO:
# ==============================================================================

# 1. Função de cálculo modularizada
def calcular_total_os(custo_pecas, horas_servico, valor_hora=120.0):
    """Calcula o total da Ordem de Serviço somando peças e mão de obra."""
    # TODO: return ...
    pass

# 2. Função de leitura segura com try/except ValueError
def ler_numero(mensagem):
    """Solicita um número decimal até o usuário digitar um valor válido."""
    # TODO: while True: try ... except ValueError: ...
    pass

# 3. Menu principal e lista de dicionários
# TODO: ordens = []
# TODO: while True: ...
