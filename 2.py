lista = []
lista.append("elemento 1")
lista.append("elemento 2")
lista.append("elemento 3")


print(lista)
lista.pop(0)
print(lista)

indice= 0
busqueda = input("Ingrese valor: ")
tamaño = len(lista)
while (indice < tamaño):
    if(lista[indice] == busqueda):
        print("IDK")
    indice = indice + 1

lista[0] = "elemento nuevo"
