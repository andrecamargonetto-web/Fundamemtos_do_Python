"""
==============================================================================
SENAI-SP · FUNDAMENTOS DE PROGRAMAÇÃO EM PYTHON (30H)
AULA 06 · EXERCÍCIO 02 — FUNÇÕES, DICIONÁRIOS, TUPLAS E try/except
==============================================================================
Objetivo: Modularizar lógica com def/return, estruturar dados em dicionários
          e blindar entradas numéricas com try/except ValueError.

ESCOLHA O NÍVEL DA SUA DUPLA:
------------------------------------------------------------------------------
🟢 PERFIL INICIANTE — Função de Média com def e return:
   Complete a função calcular_media(lista_notas) para retornar a média
   (sum(lista_notas) / len(lista_notas)) e chame para [7.5, 8.0, 9.5].

🟡 PERFIL INTERMEDIÁRIO — Dicionário de Peça + Leitura Segura:
   Crie um dicionário 'peca' com as chaves "codigo", "descricao", "preco" e
   crie uma função ler_float_seguro(msg) usando while True + try/except ValueError.

🔴 PERFIL AVANÇADO — Lista de Dicionários + Tupla de Status:
   Use uma tupla imutável STATUS_OS = ("ABERTA", "EM MANUTENÇÃO", "CONCLUÍDA").
   Cadastre 2 dicionários em uma lista e imprima um resumo formatado com f-string.
==============================================================================
"""

# ------------------------------------------------------------------------------
# 🟢 PERFIL INICIANTE — Complete o return da função:
# ------------------------------------------------------------------------------
def calcular_media(lista_notas):
    # TODO: retorne a média usando sum() e len()
    pass

# notas = [7.5, 8.0, 9.5]
# print(f"Média: {calcular_media(notas):.2f}")


# ------------------------------------------------------------------------------
# 🟡 PERFIL INTERMEDIÁRIO — Dicionário + Função protegida com try/except:
# ------------------------------------------------------------------------------
# TODO: Crie peca = {"codigo": ..., "descricao": ..., "preco": ...}
# TODO: Defina ler_float_seguro(mensagem) com while True + try/except ValueError


# ------------------------------------------------------------------------------
# 🔴 PERFIL AVANÇADO — Tupla de status + Lista de dicionários:
# ------------------------------------------------------------------------------
# STATUS_OS = ("ABERTA", "EM MANUTENÇÃO", "CONCLUÍDA")
# TODO: Monte uma lista com 2 dicionários e percorra com for.
