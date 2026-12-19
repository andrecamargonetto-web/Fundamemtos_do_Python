"""
==============================================================================
SENAI-SP · FUNDAMENTOS DE PROGRAMAÇÃO EM PYTHON (30H)
AULA 05 · PRÁTICA 04 — LAÇO while: CONTADORES, SENTINELA E VALIDAÇÃO
==============================================================================
Como usar:
  - Faça UM exercício por vez. Escreva o código abaixo do enunciado.
  - Rode, compare com o "Exemplo" e só então passe para o próximo.
  - Laço infinito? Aperte Ctrl + C no terminal.

Receita do while (confira SEMPRE as 3 peças):
  1) começa com um valor        ->  n = 5
  2) tem uma condição           ->  while n >= 1:
  3) muda a variável no corpo   ->      n -= 1

🟢 = essencial   🟡 = intermediário   🔴 = desafio
==============================================================================
"""

# ------------------------------------------------------------------------------
# 🟢 W1 — Contagem regressiva do lote
# Imprima 5, 4, 3, 2, 1 (um por linha) com while e, no final, "Esteira ligada!".
#
# Exemplo de saída:
#   5
#   4
#   3
#   2
#   1
#   Esteira ligada!
# ------------------------------------------------------------------------------
# TODO: n = 5 ... while ... n -= 1


# ------------------------------------------------------------------------------
# 🟢 W2 — Números pares
# Imprima os pares de 2 até 20 na MESMA linha (dica: print(n, end=" ")).
#
# Exemplo de saída:
#   2 4 6 8 10 12 14 16 18 20
# ------------------------------------------------------------------------------
# TODO


# ------------------------------------------------------------------------------
# 🟡 W3 — Soma de lançamentos (sentinela 0)
# Peça quantidades de peças ("Quantidade (0 para encerrar): ") até digitar 0.
# No final, mostre o total e quantos lançamentos foram feitos.
# O 0 NÃO conta como lançamento.
#
# Exemplo (entradas 4, 7, 0):
#   Total: 11 peças em 2 lançamentos
# Dica: leia ANTES do while e leia de novo NO FINAL do corpo do laço.
# ------------------------------------------------------------------------------
# TODO


# ------------------------------------------------------------------------------
# 🟡 W4 — Senha até acertar
# Peça "Senha: " até o usuário digitar SENAI2026. Conte as tentativas.
#
# Exemplo (entradas abc, senai, SENAI2026):
#   Acesso liberado após 3 tentativa(s)
# ------------------------------------------------------------------------------
# TODO


# ------------------------------------------------------------------------------
# 🟡 W5 — Validação de faixa
# Peça "Quantidade (1 a 100): ". Se for menor que 1 OU maior que 100, mostre
# "Valor inválido!" e peça de novo. Quando válido, mostre a quantidade aceita.
#
# Exemplo (entradas 150, -3, 40):
#   Valor inválido!
#   Valor inválido!
#   Quantidade aceita: 40
# ------------------------------------------------------------------------------
# TODO


# ------------------------------------------------------------------------------
# 🔴 W6 — Relatório de temperaturas (sentinela FIM)
# Leia temperaturas ("Temperatura (FIM para encerrar): ") até digitar FIM
# (aceite fim, Fim, " FIM " -> use .strip().upper()).
# No final mostre: quantidade de leituras, média, maior e menor.
# Se nenhuma leitura foi informada, mostre "Nenhuma leitura informada."
#
# Exemplo (entradas 21.5, 25, 18.0, fim):
#   Leituras: 3
#   Média: 21.5 °C
#   Maior: 25.0 °C | Menor: 18.0 °C
#
# Dica: guarde a primeira leitura como maior e menor; compare nas seguintes.
# ------------------------------------------------------------------------------
# TODO


# ------------------------------------------------------------------------------
# ⭐ DESAFIO EXTRA (para quem terminou antes)
# Refaça a W4 limitando a 3 tentativas: se errar as 3, mostre "Conta bloqueada!".
# Dica: a condição do while pode juntar duas ideias com "and".
# ------------------------------------------------------------------------------
