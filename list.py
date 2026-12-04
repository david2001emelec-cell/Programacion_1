#Aqui vamos a trabajar con listas

#listas de frutas
frutas=["Manzanas","Pera","Uva","True"]
print(frutas)
numeros=[10,20,30,40]
print(numeros)

#accerder a un element de la lista
print(frutas[0])
print(frutas[1])
print(frutas[2])
print(frutas[3])
#print(frutas[3]) aqui me genera un IndexError

#Agregar Elementos
frutas.append("Banana") #Agrega al final de la lista
print(frutas)
frutas.insert(1,"Mango") #Insertar en una posicion expecifica
print(frutas)

#Modificar un elemento
frutas[0]="sandias"
print(frutas)

#Eliminar elemento
frutas.remove("sandias") #Indicando el valor
print(frutas)

frutas.pop(2) #Eliminar por posicion
print(frutas)
