"""
==============================================================================
SENAI-SP · FUNDAMENTOS DE PROGRAMAÇÃO EM PYTHON (30H)
AULA 04 · EXERCÍCIO 01 — MODO DETETIVE (DOIS-PONTOS, INDENTAÇÃO E ==)
==============================================================================
Como praticar em dupla (Piloto & Copiloto):
1. Descomente o desafio do seu nível.
2. Execute, leia o SyntaxError / IndentationError / falha lógica e corrija!
==============================================================================
"""

# ------------------------------------------------------------------------------
# 🟢 PERFIL INICIANTE — Bug 1: Faltou o dois-pontos ':' no final do if
# Descomente, rode e observe SyntaxError: expected ':'
# ------------------------------------------------------------------------------
# temperatura = 5
# if temperatura <= 6
#     print("Aprovado")


# ------------------------------------------------------------------------------
# 🟡 PERFIL INTERMEDIÁRIO — Bug 2: IndentationError e confusão de '=' com '=='
# Descomente as linhas abaixo, encontre os DOIS problemas e corrija:
# ------------------------------------------------------------------------------
# codigo = 999
# if codigo = 999:
# print("Acesso liberado!")


# ------------------------------------------------------------------------------
# 🔴 PERFIL AVANÇADO — Bug 3: Ordem errada das condições (bug silencioso!)
# O código abaixo NÃO dá erro de sintaxe, mas classifica 90 km/h como "Atenção"
# em vez de "Multa grave"! Descubra o porquê e corrija a ordem dos testes:
# ------------------------------------------------------------------------------
# velocidade = 95
# if velocidade > 60:
#     print("Atenção: acima de 60 km/h")
# elif velocidade > 80:
#     print("Multa grave: acima de 80 km/h")
