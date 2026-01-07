#8. Elabore um programa que pergunte o nome do utilizador, depois usando o nome
#que o utilizador introduziu pergunte em que ano nasceu, e por fim diga o nome que o
#utilizador introduziu e a respetiva idade:

Nome=input("insira o seu nome: ")

ano=int(input(Nome,"em que ano nascheste? "))

subtração=ano-2026

print("nome",Nome,"idade",subtração)