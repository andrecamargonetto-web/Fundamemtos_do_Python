"""
==============================================================================
SENAI-SP · FUNDAMENTOS DE PROGRAMAÇÃO EM PYTHON (30H)
AULA 06 · EXERCÍCIO 01 — MODO DETETIVE (ValueError, return E KeyError)
==============================================================================
Como praticar em dupla (Piloto & Copiloto):
1. Descomente o desafio do seu nível.
2. Execute, teste uma entrada inválida (como 'abc') e corrija!
==============================================================================
"""

# ------------------------------------------------------------------------------
# 🟢 PERFIL INICIANTE — Bug 1: Programa cai se digitar letras no float()
# Descomente, digite 'abc' quando pedir Horas, veja ValueError e proteja com try/except:
# ------------------------------------------------------------------------------
# horas = float(input("Horas trabalhadas: "))
# print("Horas:", horas)


# ------------------------------------------------------------------------------
# 🟡 PERFIL INTERMEDIÁRIO — Bug 2: Função sem 'return' devolve None!
# Descomente, veja o TypeError ou None ao calcular e adicione 'return':
# ------------------------------------------------------------------------------
# def calcular_desconto(valor, taxa):
#     resultado = valor - (valor * taxa / 100)
#
# total = calcular_desconto(200.0, 10)
# print("Total com desconto:", total)


# ------------------------------------------------------------------------------
# 🔴 PERFIL AVANÇADO — Bug 3: KeyError ao acessar chave inexistente no dicionário
# Descomente e corrija usando o nome exato da chave ou .get():
# ------------------------------------------------------------------------------
# peca = {"codigo": 1050, "descricao": "Bomba Hidráulica", "preco": 850.0}
# print("Valor:", peca["valor"])
