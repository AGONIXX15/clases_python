


# index => busca el indice de x elemento o subcadena
# devuelve donde inicia la subcadena o la letra
string1: str = "caca hola mundo Ð"

print(string1.index("la"))

# capitalize devuelve otro string con la primer letra mayuscula
print(string1.capitalize()) # pone la primer la letra mayuscula

# casefold convierte a minuscula de forma agresiva
print(string1.casefold())

# lower convierte todo a minuscula
print(string1.lower())

# upper convierte todo a mayuscula
print(string1.upper())

# split => recibe un parametro que es una cadena y separa cada elemento elemento
# en un arreglo separado por el separador
print(string1.split("hola")) # ["hol", " mundo "]

# convertir strings a listas

string2 = "sapo"
lista = list(string2)

# join => une los elementos de la lista
# "como lo queres unir".join(la lista a unir)
print("-".join(lista))

# slicing
# lista[inicio=0:fin=len(lista):incremento=1]
string3 = string2[::2]
print(string3)

