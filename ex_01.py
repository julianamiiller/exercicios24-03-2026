"""1) Comparação de Idades: Escreva um programa que solicita ao usuário para
inserir duas idades diferentes. O programa deve imprimir qual das duas é
maior ou se ambas são iguais."""

idade1 = int(input("Digite a primeira idade: "))
idade2 = int(input("Digte a segunda idade: "))

if idade1 > idade2:
    print(f'A idade {idade1} é maior que idade {idade2}')
elif idade1 == idade2:
    print(f'As duas idades digitadas são iguais. ')
else:
    print(f"a idade {idade2} é maior que a idade {idade1}")

'''2) Aprovado ou Reprovado: Crie um programa que pede ao usuário para inserir
a nota final em uma disciplina. Se a nota for igual ou superior a 70, imprima
"Aprovado". Caso contrário, imprima "Reprovado".'''

nota = float(input('Digite a sua nota: '))
if nota >=70:
    print("Aprovado!")
else: 
    print('Reprovado!')

'''3) Maior de Três Números: Desenvolva um programa que recebe três números
diferentes do usuário e determina qual é o maior deles.'''

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))
num3 = float(input("Digite o terceiro número: "))

maior = num1 

if num2 > maior: 
    maior = num2 
if num3 > maior:
    maior = num3
print(f'O numero maior é {maior}') 

    
'''4) Faixas Etárias: Implemente um programa que recebe uma idade do usuário
e classifica a pessoa como "Criança" (até 12 anos), "Adolescente" (13 a 17
anos), "Adulto" (18 a 64 anos) ou "Idoso" (65 anos ou mais).'''

idade = int(input("Digite sua idade: "))
if idade <= 12:
    print("Criança")
elif idade <= 17:
    print("Adolescente")
elif idade <= 64:
    print("Adulto")
else:
    print("Idoso")

'''5) Bilhete de Transporte: Escreva um programa que pergunta a idade do
usuário. Se a pessoa tiver 65 anos ou mais, imprima "Direito a gratuidade".
Caso contrário, não imprima nada.
'''

transp = int(input("Digite sua idade: "))
if transp >= 65:
    print("Direito a gratuidade")

'''6) Classificação de Filmes: Desenvolva um programa que, baseado na idade
inserida pelo usuário, informe se a pessoa está autorizada a assistir a um
filme classificado como R (restrito a maiores de 18 anos).'''

idade_filme = int(input("Digite sua idade: "))

if idade_filme >= 18:
    print("Autorizada a assistir ao filme classificado como R.")
else:
    print("Não autorizada.")

'''7) Senha de Acesso: Crie um programa que solicita ao usuário para digitar uma
senha. Se a senha inserida for "abc12'''

senha = input("Digite a senha: ")

if senha == "abc123":
    print("Acesso concedido")
else:
    print("Senha incorreta")

'''8) Temperatura Ideal: Implemente um programa que recebe uma temperatura
em graus Celsius. Baseado no valor, classifique e imprima se está "Muito
frio" (abaixo de 5ºC), "Frio" (5ºC a 15ºC), "Agradável" (16ºC a 25ºC),
"Quente" (26ºC a 35ºC), ou "Muito quente" (acima de 35ºC).'''

temp = float(input("Digite a temperatura em Graus Celsius: "))
if temp < 5:
    print("Muito frio")
elif 5 <= temp <= 15:
    print("Frio")
elif 16 <= temp <= 25:
    print("Agradável")
elif 26 <= temp <= 35:
    print("Quente")
else:
    print("Muito quente")

'''9) Par ou Ímpar: Desenvolva um programa que recebe um número inteiro e
imprime "Par" se o número for par ou "Ímpar" se for ímpar.'''

numero = int(input("Digite um número inteiro: "))
if numero % 2 == 0:
    print("Par")
else:
    print("Ímpar")


'''10)Validação de Entrada: Escreva um programa que pede ao usuário para
responder "sim" ou "não". Se a resposta for diferente destas opções,
continue perguntando até que a entrada seja válida.'''

resposta = ""
while resposta not in ["sim", "não"]:
    resposta = input("Responda 'sim' ou 'não': ").lower()
print(f"Entrada válida: {resposta}")


# Juliana Miiller - 202514893