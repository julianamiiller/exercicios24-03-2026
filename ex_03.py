# GERAL

'''1) Star Trek - A Conferência de Paz Intergaláctica: Um diplomata da Federação
deve participar de uma conferência de paz intergaláctica em um planeta
neutro. Para ser admitido, ele precisa ter uma credencial de segurança de
nível 5 ou superior e estar acompanhado de pelo menos dois guardas. Se
estas condições forem cumpridas, imprima "Acesso concedido à conferência".
Caso contrário, imprima "Acesso negado".'''

credencial = int(input("Nível da credencial de segurança: "))
guardas = int(input("Quantidade de guardas: "))

if credencial >= 5 and guardas >= 2:
    print("Acesso concedido à conferência")
else:
    print("Acesso negado")

'''2) Interestelar - Navegação por Wormholes: O piloto Cooper precisa atravessar
um wormhole. A nave só pode entrar no wormhole se a velocidade atual
estiver entre 99,000 e 101,000 km/s e o escudo de radiação estiver ativo.
Verifique essas condições e imprima se a nave pode ou não entrar no
wormhole.'''

velocidade = float(input("Velocidade atual (km/s): "))
escudo = input("Escudo de radiação ativo? (sim/não): ").lower()

if 99000 <= velocidade <= 101000 and escudo == "sim":
    print("A nave pode entrar no wormhole.")
else:
    print("A nave não pode entrar no wormhole.")


'''3) Star Wars - Identificação de Droides: Um droide de batalha infiltrado está
tentando acessar a base rebelde. Todo droide que acessa a base precisa ter
um sinal de ID que comece com "RB" e tenha uma carga de energia superior
a 70%. Escreva um programa que verifique essas condições e determine se
o acesso deve ser concedido ou não'''

id_droide = input("ID do droide: ")
energia = float(input("Carga de energia (%): "))

if id_droide.startswith("RB") and energia > 70:
    print("Acesso concedido.")
else:
    print("Acesso negado.")

'''4) Arsène Lupin - O Grande Roubo no Museu: Arsène Lupin planeja roubar uma
joia preciosa que só é acessível quando dois sensores de segurança estão
desativados e a guarda está trocando de turno (entre 3h e 3h15 da manhã).
Crie um programa que verifique se Lupin pode proceder com seu plano.'''

sensores = input("Sensores de segurança desativados? (sim/não): ").lower()
hora = int(input("Hora 0-23: "))
minuto = int(input("Minuto 0-59: "))

if sensores == "sim" and hora == 3 and 0 <= minuto <= 15:
    print("Lupin pode proceder com seu plano.")
else:
    print("Lupin não pode proceder.")

'''5) Universo Marvel - Entrada no QG dos Vingadores: Para entrar no QG dos
Vingadores, um super-herói precisa ser membro registrado (com um código
de acesso que termina em "A") e ter uma avaliação de combate de pelo menos 75 pontos. 
Escreva um programa que verifique essas condições e imprima se
o acesso é concedido.'''

codigo = input("Código de acesso: ")
combate = float(input("Avaliação de combate (pontos): "))

if codigo.endswith("A") and combate >= 75:
    print("Acesso concedido.")
else:
    print("Acesso negado.")

'''6) Universo DC - Assembleia da Liga da Justiça: Um novo herói deseja se juntar
à Liga da Justiça. Para ser considerado, ele deve ter superpoderes
classificados como "S" ou "A" e não ser um residente de planetas
considerados hostis. Verifique essas condições e determine se ele pode ser
aceito.'''

poderes = input("Classificação dos superpoderes (S, A, B, etc.): ").upper()
planeta_hostil = input("Residente de planeta hostil? (sim/não): ").lower()
if (poderes == "S" or poderes == "A") and planeta_hostil == "não":
    print("Pode ser aceito.")
else:
    print("Não pode ser aceito.")

'''7) Star Wars - Treinamento Jedi: Um jovem Padawan está pronto para avançar
em seu treinamento. Para isso, ele precisa ter completado pelo menos 500
horas de treinamento com sabre de luz e ter uma recomendação de seu
mestre Jedi. Avalie se ele está qualificado para avançar.'''

horas_treino = float(input("Horas de treinamento com sabre de luz: "))
recomendacao = input("Possui recomendação do mestre Jedi? (sim/não): ").lower()

if horas_treino >= 500 and recomendacao == "sim":
    print("Qualificado para avançar.")
else:
    print("Não qualificado.")

'''8) Interestelar - Exploração de Novos Planetas: Antes de uma missão de
exploração começar, é necessário verificar se a gravidade do planeta é
adequada (entre 0.8 e 1.2 vezes a gravidade da Terra) e se há oxigênio
suficiente para respirar. Verifique se o planeta atende a esses critérios.'''

gravidade = float(input("Gravidade do planeta (em relação à Terra): "))
oxigenio = input("Há oxigênio suficiente? (sim/não): ").lower()

if 0.8 <= gravidade <= 1.2 and oxigenio == "sim":
    print("Planeta adequado para exploração.")
else:
    print("Planeta não adequado.")


'''9) Star Trek - Acesso a Arquivos Secretos da Federação: Um oficial quer acessar
arquivos secretos sobre tecnologia Klingon. Para acessar, ele deve ter uma
autorização especial de nível "Top Secret" e uma senha que corresponda
exatamente a "ST1234". Verifique se essas condições são atendidas.'''

autorizacao = input("Nível de autorização: ")
senha_fed = input("Senha: ")

if autorizacao == "Top Secret" and senha_fed == "ST1234":
    print("Acesso concedido.")
else:
    print("Acesso negado.")


'''10)Arsène Lupin - Fuga Espetacular: Após um roubo ousado, Lupin precisa fugir
da cena do crime usando um dos três disfarces disponíveis. Cada disfarce só
pode ser usado se a temperatura externa estiver abaixo de 5°C, a polícia não
estiver em alerta máximo, e ele não tiver usado esse disfarce nos últimos 30
dias. Verifique se Lupin pode usar seu disfarce escolhido para escapar.'''

temp_ext = float(input("Temperatura externa (°C): "))
alerta_policia = input("Polícia em alerta máximo? (sim/não): ").lower()
dias_disfarce = int(input("Há quantos dias usou este disfarce? "))

if temp_ext < 5 and alerta_policia == "não" and dias_disfarce >= 30:
    print("Lupin pode usar este disfarce para escapar.")
else:
    print("Lupin não pode usar este disfarce.")

# Juliana Miiller - 202514893    