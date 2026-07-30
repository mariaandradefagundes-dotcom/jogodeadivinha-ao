#Jogo da forca
print("*********************************")
print("Bem vindo ao jogo da forca!")
print("*********************************")

palavrasecreta = "forte"
letrasecertadas = ["_","_","_","_","_","_"]

enforcou = false
acertou = false

while(not enforcou and not acertou):
   chute = input("Qual letra?")
   chute = chute.strip()

  index = 0
  for letra in palavrasecreta:
    if(chute. upper() == letra.upper()):
        print ("Encontrei a letra {} na posição".format(letra, index))
   print ("jogando")

   print ("Fim de jogo")