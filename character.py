dados = []

personagem1 = []
personagem2 = []
personagem3 = []

nome1 = input("")
ataque1 = int(input(""))
defesa1 = int(input(""))

personagem1.append(nome1)
personagem1.append((ataque1,defesa1))

nome2 = input("")
ataque2 = int(input(""))
defesa2 = int(input(""))

personagem2.append(nome2)
personagem2.append((ataque2,defesa2))

nome3 = input("")
ataque3 = int(input(""))
defesa3 = int(input(""))

personagem3.append(nome3)
personagem3.append((ataque3,defesa3))

dados.append(personagem1)
dados.append(personagem2)
dados.append(personagem3)

print(dados)

#ataque
if ataque1 > ataque2 and ataque1 > ataque3:
    print("Ataque " + nome1 + " " + str(ataque1))

elif ataque2 > ataque1 and ataque2 > ataque3:
    print("Ataque " + nome2 + " " + str(ataque2))

elif ataque3 > ataque2 and ataque3 > ataque1:
    print("Ataque " + nome3 + " " + str(ataque3))

elif ataque1 == ataque2 or ataque1 == ataque3:
    print("Ataque " + nome1 + " " + str(ataque1))

elif ataque2 == ataque1 or ataque2 == ataque3:
    print("Ataque " + nome2 + " " + str(ataque2))


#defesa
if defesa1 > defesa2 and defesa1 > defesa3:
    print("Defesa " + nome1 + " " + str(defesa1))

elif defesa2 > defesa1 and defesa2 > defesa3:
    print("Defesa " + nome2 + " " + str(defesa2))

elif defesa3 > defesa2 and defesa3 > defesa1:
    print("Defesa " + nome3 + " " + str(defesa3))

elif defesa1 == defesa2 or defesa1 == defesa3:
    print("Defesa " + nome1 + " " + str(defesa1))

elif defesa2 == defesa1 or defesa2 == defesa3:
    print("Defesa " + nome2 + " " + str(defesa2))