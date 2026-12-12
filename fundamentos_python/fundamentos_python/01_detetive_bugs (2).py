"""
==============================================================================
SENAI-SP · FUNDAMENTOS DE PROGRAMAÇÃO EM PYTHON (30H)
AULA 05 · EXERCÍCIO 01 — MODO DETETIVE (LAÇO INFINITO E ÍNDICES)
==============================================================================
Como praticar em dupla (Piloto & Copiloto):
1. Descomente o desafio do seu nível.
2. Execute (dica: se travar em laço infinito, aperte Ctrl+C no terminal!) e corrija!
==============================================================================
"""

# ------------------------------------------------------------------------------
# 🟢 PERFIL INICIANTE — Bug 1: Laço infinito no while!
# O código abaixo nunca para porque 'contador' não muda!
# Descomente, veja o loop (pare com Ctrl+C se rodar local) e adicione contador += 1:
# ------------------------------------------------------------------------------
# contador = 1
# while contador <= 3:
#     print("Contagem:", contador)


# ------------------------------------------------------------------------------
# 🟡 PERFIL INTERMEDIÁRIO — Bug 2: IndexError em lista de 3 sensores
# Uma lista de 3 itens tem índices 0, 1 e 2! Descomente e corrija o índice 3:
# ------------------------------------------------------------------------------
# sensores = ["TC-01", "TC-02", "TC-03"]
# print("Último sensor:", sensores[3])


# ------------------------------------------------------------------------------
# 🔴 PERFIL AVANÇADO — Bug 3: A sentinela "FIM" entrou na lista!
# Rode o trecho lógico abaixo (simulando entrada) ou corrija a ordem no while:
# Por que "FIM" acabou sendo adicionado na lista antes de parar?
# ------------------------------------------------------------------------------
# itens = []
# item = "alicate"
# while item != "FIM":
#     item = input("Ferramenta (FIM para sair): ")
#     itens.append(item)  # BUG: adiciona mesmo quando digita FIM!
# print("Itens gravados:", itens)
