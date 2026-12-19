"""
==============================================================================
SENAI-SP · FUNDAMENTOS DE PROGRAMAÇÃO EM PYTHON (30H)
AULA 05 · EXERCÍCIO 02 — LAÇOS while, for, range() E LISTAS
==============================================================================
Objetivo: Automatizar repetições com while/for e armazenar itens em listas.

ESCOLHA O NÍVEL DA SUA DUPLA:
------------------------------------------------------------------------------
🟢 PERFIL INICIANTE — Tabuada com for e range():
   Complete o laço for abaixo para imprimir a tabuada do 6 de 1 até 10.
   Lembre-se: range(1, 11) vai de 1 até 10!

🟡 PERFIL INTERMEDIÁRIO — Gerenciando Lista de Peças:
   Partindo de pecas = ["Parafuso", "Porca", "Arruela"]:
   - Adicione "Rolamento" e "Correia" com .append()
   - Imprima cada item usando for e mostre o total com len(pecas).

🔴 PERFIL AVANÇADO — Triagem Automática com Duas Listas (for + if):
   Percorra amostras = [100.2, 94.8, 104.5, 106.1, 99.0, 95.5].
   Separe em aprovadas (entre 95.0 e 105.0) e reprovadas (fora da faixa)
   e imprima as duas listas com suas quantidades!
==============================================================================
"""

# ------------------------------------------------------------------------------
# 🟢 PERFIL INICIANTE — Complete o range(1, 11):
# ------------------------------------------------------------------------------
# base = 6
# for mult in range(___, ___):
#     print(f"{base} x {mult} = {base * mult}")


# ------------------------------------------------------------------------------
# 🟡 PERFIL INTERMEDIÁRIO — Manipule a lista com .append(), for e len():
# ------------------------------------------------------------------------------
pecas = ["Parafuso", "Porca", "Arruela"]
# TODO: Adicione "Rolamento" e "Correia", percorra com for e imprima len(pecas)


# ------------------------------------------------------------------------------
# 🔴 PERFIL AVANÇADO — Triagem de amostras em duas listas:
# ------------------------------------------------------------------------------
amostras = [100.2, 94.8, 104.5, 106.1, 99.0, 95.5]
aprovadas = []
reprovadas = []
# TODO: Percorra amostras com for e use if/else para dar .append() na lista certa
