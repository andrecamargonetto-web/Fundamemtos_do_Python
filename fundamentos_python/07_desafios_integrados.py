"""
==============================================================================
SENAI-SP · FUNDAMENTOS DE PROGRAMAÇÃO EM PYTHON (30H)
AULA 05 · PRÁTICA 07 — DESAFIOS INTEGRADOS (while + for + if + listas)
==============================================================================
Aqui você junta TUDO o que já viu: input, conversão, decisão, laços e listas.
Estes quatro programas têm a mesma estrutura de um sistema de verdade:
  - ler dados em um laço
  - guardar numa lista
  - processar com for/if
  - mostrar um relatório

Faça em dupla (Piloto e Copiloto trocam a cada exercício).
==============================================================================
"""

# ------------------------------------------------------------------------------
# 🟡 D1 — Caixa da lanchonete
# Peça o preço de cada item ("Preço do item (0 para fechar): ") até digitar 0,
# guardando os preços em uma lista. Depois mostre:
#   - quantos itens foram vendidos
#   - o item mais caro
#   - o total; se passar de R$ 100,00, aplique 10% de desconto e mostre o valor
#     do desconto.
#
# Exemplo (entradas 25.50, 40, 50, 0):
#   Itens: 3
#   Item mais caro: R$ 50.00
#   Desconto de 10%: -R$ 11.55
#   Total a pagar: R$ 103.95
# ------------------------------------------------------------------------------
# TODO


# ------------------------------------------------------------------------------
# 🔴 D2 — Menu de ordens de serviço (laço com menu)
# Mostre este menu repetidamente até o usuário escolher 4:
#   1) Adicionar  2) Listar  3) Concluir a primeira  4) Sair
#
#   1 -> pede a descrição e adiciona na lista
#   2 -> lista numerada (se vazia: "Nenhuma OS pendente.")
#   3 -> remove e mostra a primeira ("Concluída: ..."); se vazia, avisa
#   4 -> encerra com "Até logo!"
#   outro valor -> "Opção inválida!"
#
# Este é o esqueleto do projeto final do curso!
# Dica: opcao = ""  e  while opcao != "4":
# ------------------------------------------------------------------------------
ordens = []
# TODO


# ------------------------------------------------------------------------------
# 🔴 D3 — Adivinhe o número
# O número secreto é 42. O jogador tem NO MÁXIMO 7 palpites
# ("Palpite 1/7: "). A cada erro diga "Maior!" (o secreto é maior que o palpite)
# ou "Menor!". No final:
#   acertou -> "Acertou em N tentativa(s)!"
#   errou todos -> "Fim de jogo. O número era 42."
#
# Exemplo (palpites 50, 30, 42):
#   Menor!
#   Maior!
#   Acertou em 3 tentativa(s)!
# Dica: o while precisa de duas condições: ainda há tentativas E ainda não acertou.
# ------------------------------------------------------------------------------
secreto = 42
# TODO


# ------------------------------------------------------------------------------
# 🔴 D4 — Portaria com crachás
# Crachás autorizados: A100, A200, A300 e B100 (guarde numa lista).
# Leia crachás ("Crachá (FIM para encerrar): ") até FIM, com .strip().upper().
# Para cada um, mostre "Acesso liberado" ou "Acesso NEGADO".
# No final mostre quantos foram liberados, quantos negados e a lista dos
# crachás negados (se houver).
#
# Exemplo (entradas a100, X999, b100, fim):
#   Acesso liberado
#   Acesso NEGADO
#   Acesso liberado
#   Liberados: 2 | Negados: 1
#   Crachás negados: ['X999']
# ------------------------------------------------------------------------------
autorizados = ["A100", "A200", "A300", "B100"]
# TODO


# ------------------------------------------------------------------------------
# ⭐ DESAFIO EXTRA
# Na D3, em vez de fixar 42, importe o módulo random e sorteie o número:
#   import random
#   secreto = random.randint(1, 100)
# ------------------------------------------------------------------------------
