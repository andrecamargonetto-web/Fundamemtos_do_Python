
temperatura = 5
if temperatura <= 6:
    print("Aprovado")

    codigo = 999
if codigo == 999:
    print("Acesso liberado!")

velocidade = 95
if velocidade >= 80:
    print("Atenção: acima de 80 km/h")
elif velocidade <= 60:
    print("Atenção: acima de 60 km/h")
else:
    print("Multa Grave")    


velocidade = int(input("Velocidade (Km/h):"))
if velocidade >= 80:
    print("Atenção: acima de 80 km/h")
elif velocidade <= 60:
    print("Atenção: acima de 60 km/h")
else:
    print("Multa Grave")  