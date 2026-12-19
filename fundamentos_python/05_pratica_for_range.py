"""
==============================================================================
SENAI-SP · FUNDAMENTOS DE PROGRAMAÇÃO EM PYTHON (30H)
AULA 05 · PRÁTICA 05 — LAÇO for E range()
==============================================================================
Quando usar cada laço:
  - Sei QUANTAS vezes repetir  ->  for + range()
  - Só sei QUANDO parar        ->  while

range() em 3 formatos:
  range(5)          ->  0 1 2 3 4        (começa em 0, o 5 não entra)
  range(1, 6)       ->  1 2 3 4 5        (o último não entra!)
  range(0, 101, 10) ->  0 10 20 ... 100  (de 10 em 10)
  range(10, 0, -1)  ->  10 9 8 ... 1     (de trás para frente)

🟢 = essencial   🟡 = intermediário   🔴 = desafio
==============================================================================
"""

# ------------------------------------------------------------------------------
# 🟢 F1 — Tabuada
# Peça um número ("Tabuada de: ") e imprima a tabuada de 1 a 10.
#
# Exemplo (entrada 6):
#   6 x 1 = 6
#   6 x 2 = 12
#   ...
#   6 x 10 = 60
# ------------------------------------------------------------------------------
# TODO


# ------------------------------------------------------------------------------
# 🟢 F2 — range com passo
# a) Imprima as temperaturas de 0 a 100 de 10 em 10, com "°C" (uma por linha).
# b) Imprima a contagem 10 9 8 ... 1 na mesma linha e termine com "Partida!".
#
# Exemplo de saída (parte b):
#   10 9 8 7 6 5 4 3 2 1 Partida!
# ------------------------------------------------------------------------------
# TODO


# ------------------------------------------------------------------------------
# 🟡 F3 — Soma de 1 até N (acumulador)
# Peça N ("Somar de 1 até: ") e some todos os inteiros de 1 até N.
# Atenção ao fim do range: para incluir o N, use range(1, N + 1).
#
# Exemplo (entrada 12):
#   Soma de 1 a 12 = 78
# ------------------------------------------------------------------------------
# TODO


# ------------------------------------------------------------------------------
# 🟡 F4 — Tabela de preços
# Um item custa R$ 12,50. Mostre o preço de 1 a 10 unidades, alinhado.
# Dica: f"{q:>2} un = R$ {q * preco:>7.2f}"
#
# Exemplo de saída:
#    1 un = R$   12.50
#    2 un = R$   25.00
#   ...
#   10 un = R$  125.00
# ------------------------------------------------------------------------------
# TODO


# ------------------------------------------------------------------------------
# 🟡 F5 — Contador com filtro (for + if)
# Conte quantos números entre 1 e 100 são múltiplos de 3 (use %).
#
# Resultado esperado:
#   Múltiplos de 3 entre 1 e 100: 33
# ------------------------------------------------------------------------------
# TODO


# ------------------------------------------------------------------------------
# 🟡 F6 — Escada de asteriscos
# Peça a altura ("Altura: ") e desenhe a escada. Dica: "*" * 3 vale "***".
#
# Exemplo (entrada 4):
#   *
#   **
#   ***
#   ****
# ------------------------------------------------------------------------------
# TODO


# ------------------------------------------------------------------------------
# 🔴 F7 — Juros compostos (valor que cresce a cada volta)
# Um capital de R$ 1000,00 rende 2% ao mês. Mostre o saldo mês a mês, de 1 a 12.
# A cada volta: capital = capital * 1.02
#
# Exemplo de saída:
#   Mês  1: R$  1020.00
#   Mês  2: R$  1040.40
#   ...
#   Mês 12: R$  1268.24
# ------------------------------------------------------------------------------
# TODO


# ------------------------------------------------------------------------------
# 🔴 F8 — Agenda de manutenção
# Para os ciclos de 1 a 30: a cada 3 ciclos há manutenção; a cada 5, lubrificação;
# a cada 15, as duas. Imprima SÓ os ciclos com alguma tarefa.
# Dica: teste o múltiplo de 15 PRIMEIRO (a ordem do if/elif importa!).
#
# Exemplo de saída:
#   Ciclo  3: manutenção
#   Ciclo  5: lubrificação
#   Ciclo  6: manutenção
#   ...
#   Ciclo 15: manutenção + lubrificação
#   ...
# ------------------------------------------------------------------------------
# TODO


# ------------------------------------------------------------------------------
# ⭐ DESAFIO EXTRA
# Mostre a tabuada de 1 a 10 completa (um laço for DENTRO de outro for),
# com cada linha da tabuada em uma linha do terminal.
# ------------------------------------------------------------------------------
