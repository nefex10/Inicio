idade = float(input('Insira a idade '))
print("a idade é", float(idade))
nao_vota = 15
votofacultativo_min = 16
votofacultativo_max = 17
votoobrigatorio_min = 18
votoobrigatorio_max = 70

if  idade <= nao_vota:
     print("Nao vota")
elif votofacultativo_min <= idade <= votofacultativo_max or idade  >= votoobrigatorio_max:
     print("Voto facultativo")
elif votoobrigatorio_min <= idade < votoobrigatorio_max:
    print("Voto obrigatorio")
elif 0 > idade > 100:
     print("Idade invalida") 

     