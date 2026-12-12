"""
==============================================================================
SENAI-SP · FUNDAMENTOS DE PROGRAMAÇÃO EM PYTHON (30H)
AULA 02 · EXERCÍCIO 02 — VARIÁVEIS, TIPOS PRIMITIVOS E type()
==============================================================================
Objetivo: Representar dados na memória usando str, int, float e bool,
          respeitando snake_case e verificando tipos com type().
Regra: Ainda NÃO usamos input() nem if nesta aula!

ESCOLHA O NÍVEL DA SUA DUPLA:
------------------------------------------------------------------------------
🟢 PERFIL INICIANTE — Inspecionando tipos com type():
   Substitua os '___' pela função que revela o tipo de cada variável.

🟡 PERFIL INTERMEDIÁRIO — Ficha de Equipamento Industrial:
   Crie 4 variáveis em snake_case para um motor ou ferramenta à sua escolha:
   - nome_equipamento (str)
   - voltagem (int: 127, 220 ou 380)
   - potencia_cv (float: ex: 7.5)
   - em_operacao (bool: True ou False)
   Imprima a ficha usando molduras da Aula 01 e mostre o type() de cada uma.

🔴 PERFIL AVANÇADO — Notação Científica e Precisão:
   Crie variáveis para a velocidade da luz (3e8) e carga do elétron (1.6e-19).
   Mostre os valores e comprove com type() que ambos pertencem a float!
   Bônus: explique em um comentário (#) por que CEP e código de barras são str.
==============================================================================
"""

# ------------------------------------------------------------------------------
# 🟢 PERFIL INICIANTE — Troque '___' por type:
# ------------------------------------------------------------------------------
peso_caixa = 12.8
codigo_rastreio = "BR987654321SP"
entregue = False

# Descomente as 3 linhas abaixo após trocar '___' por type:
print("Tipo do peso:", type(peso_caixa))
print("Tipo do rastreio:", type(codigo_rastreio))
print("Tipo do status:", type(entregue))



# ------------------------------------------------------------------------------
# 🟡 PERFIL INTERMEDIÁRIO — Crie sua ficha técnica de equipamento abaixo:
# ------------------------------------------------------------------------------
# TODO: Declare as 4 variáveis em snake_case e imprima a ficha formatada.

nome_equipamento = "motor eletrico"
voltagem = "220V" 
potencia_cv =  "5CV"
em_operacao = True
 
print("equipamento :", nome_equipamento)
print("tensao:", voltagem)
print("potencia:", potencia_cv)
print(em_operacao)


# ------------------------------------------------------------------------------
# 🔴 PERFIL AVANÇADO — Notação científica com float e comentário explicativo:
# ------------------------------------------------------------------------------
# TODO: Declare velocidade_luz = 3e8 e carga_eletron = 1.6e-19 e confira type().
