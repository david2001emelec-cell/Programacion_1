#Ingreso por teclado
#Trabajo autonomo, revisar como evitar si el usuario ingresa texto no se caiga o entre
#en un error el sistema
#strip elimina espacios
#upper todo mayuscula, lower(), upper(), capitalize, title(),
#La longitud len()
nombre= input("ingrese su nombre").strip().capitalize()
edad= int(input("Ingrese su edad:").lower().strip())
precio= float(input("Ingrese el precio"))

#La f antes de la comillas permite insertar variables directamente
#en un cadena de texto, f(cadena formateada)
print(f"Hola {nombre}, tienes {edad} años")
print(edad)

print("Longitud de nombre", len(nombre))
#print("Hola", nombre)
#print("Su edad es":edad)

#CONVERTIR EN MAYUSCULA
if edad >= 18:
    print("Es mayor de edad")
else: 
    print("Es menor de edad")

#= asogna un valor, == compara 2 valores, : indica el incio

#Estructuras repetitivas
for i in range(5):
    print(i)
for i in range(1,5):
    print(i)


frutas=["Manzana","Pera","Uva"]
for fruta in frutas:
    print(fruta)

#Inclemento de 2 en 2 
for i in range(0,11,2):
    print(i)

#i=0 Esto hace infinito
#while i < 5:
#    print(i)

i=0
while i<5:
    print(i)
    i=i+1
    #Break