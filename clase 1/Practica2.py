print("ingesa tu frase:")
frase = input("")
lista= frase.split()
print("Lista de palabras : ", lista)

print("palabras en mayusculas: ")
for l in lista:
    print(l.upper())

buscar=input("¿que palabras quieres contar?")
contador= lista.count(buscar)
print("la palabra aparece:", contador)

reemplazar = input("que palabra quieres cambiar?:")
nueva= input("ingresa la nueva palabra: ")
fras = frase.replace(reemplazar,nueva)
print("frase cambiada: ",fras)

#Angel Sebastian de Anda Rodriguez