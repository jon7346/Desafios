usuario = str(input("insira uma palavra para contarmos as vogais ")) 

vogais = ["a", "e", "i", "o", "u" ]

for letras in usuario : 
    if letras in vogais : 
     print(letras + " é vogal")
    