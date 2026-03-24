#LÓGICAS

'''1) Classificação por Altura e Idade: Implemente um programa que recebe a
altura (em metros) e a idade de uma pessoa. Verifique se ela pode entrar em
um brinquedo que requer altura mínima de 1,40m e idade mínima de 12 anos.
Imprima a permissão ou restrição.'''

altura = float(input("Digite a altura em metros: "))
idade = int(input("Digite a idade: "))

if altura >= 1.40 and idade >= 12:
    print("Entrada permitida!")
else:
    print("Entrada não autorizada.")

'''2) Elegibilidade para Emprego: Crie um programa que recebe a idade e a
experiência de trabalho (em anos) de um candidato. Se o candidato tiver mais
de 21 anos e pelo menos 2 anos de experiência, imprima "Apto para o
emprego".'''

idade = int(input("Digite a idade do candidato: "))
experiencia = int(input("Digite os anos de experiência: "))

if idade > 21 and experiencia >= 2:
    print("Apto para o emprego.")
else:
    print("Não apto para o emprego.")
'''3) Escolha de Plano de Saúde: Desenvolva um programa que, baseado na idade
e no estado de saúde do usuário (bom, médio, ruim), determine se ele é
elegível para o plano de saúde premium (requer menos de 40 anos e boa
saúde).'''

plano_idade = int(input("Digite a idade: "))
estado_saude = input("Estado de saúde (bom, médio, ruim): ").lower()

if plano_idade < 40 and estado_saude == "bom":
    print("Elegível para o plano de saude premium.")
else:
    print("Não elegível para o plano de saude premium.")

'''4) Desconto na Compra: Implemente um programa que calcula se uma compra
de um número de itens superior a 100 e um valor total superior a 500 reais é
elegível para um desconto de 10%.'''

itens = int(input("Quantidade de itens: "))
valor_total = float(input("Valor total da compra: "))

if itens > 100 and valor_total > 500:
    print("Elegível para desconto de 10%.")
else:
    print("Não elegível para desconto.")

'''5) Taxa de Juros: Escreva um programa que determine a taxa de juros de um
empréstimo com base no score de crédito do solicitante (ótimo, bom, regular)
e no valor solicitado (mais de 5000 reais).'''

score = input("Score de crédito (ótimo, bom, regular): ").lower()
valor_solicitado = float(input("Valor solicitado: "))
if score in ["ótimo", "bom", "regular"] and valor_solicitado > 5000:

    if score == "ótimo":
        print("Taxa de juros: 2%.")

    elif score == "bom":
        print("Taxa de juros: 5%.")

    else:
        print("Taxa de juros: 10%.")

else:
    print("Solicitação não atende aos critérios.")


'''6) Habilitação para Dirigir: Implemente um programa que pergunta a idade e se
a pessoa já completou o curso de direção. Informe se a pessoa pode dirigir
baseado em ser maior de 18 anos e ter completado o curso.'''

idade = int(input("Digite a idade: "))
curso = input("Completou o curso de direção? (sim/não): ").lower()

if idade >= 18 and curso == "sim":
    print("Pode dirigir.")
else:
    print("Não pode dirigir.")

'''7) Cinema Gratuito: Crie um programa que verifica se uma pessoa com mais de
70 anos ou menos de 12 anos e acompanhada por um adulto pode assistir ao
cinema gratuitamente.'''

idade_cine = int(input("Digite a idade: "))
acompanhado = input("Está acompanhado por um adulto? (sim/não): ").lower()

if (idade_cine > 70 or idade_cine < 12) and acompanhado == "sim":
    print("Pode assistir ao cinema gratuitamente.")
else:
    print("Não elegível para gratuidade.")

'''8) Permissão para Evento Esportivo: Desenvolva um programa que verifica se
os participantes de um evento esportivo, com menos de 50 anos e possuindo
um atestado médico válido, estão aptos a se inscrever.'''

idade_esp = int(input("Digite a idade: "))
atestado = input("Possui atestado médico válido? (sim/não): ").lower()

if idade_esp < 50 and atestado == "sim":
    print("Apto a se inscrever no evento esportivo.")
else:
    print("Não apto.")

'''9) Verificação de Login: Implemente um programa que solicita um nome de
usuário e senha. Verifique se ambos estão corretos (suponha "usuario" e
"senha123" como corretos) para permitir o acesso.'''

usuario_inp = input("Digite o nome de usuário: ")
senha_inp = input("Digite a senha: ")

if usuario_inp == "usuario" and senha_inp == "senha123":
    print("Acesso concedido.")
else:
    print("Acesso negado.")
'''10)Alerta de Temperatura Extrema: Crie um programa que emite um alerta se a
temperatura está acima de 35ºC ou abaixo de 0ºC, indicando condições
climáticas extremas'''

temp_ext = float(input("Digite a temperatura: "))
if temp_ext > 35 or temp_ext < 0:
    print("Alerta! Condições climáticas extremas.")
else:
    print("Temperatura dentro da normalidade.")

# Juliana Miiller - 202514893    