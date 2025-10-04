

# anotaciones de variables
a: int = 5

# tipos que existen en python
# enteros => int
# decimales => float
# cadenas(string) = str
# valores constantes se declaran en mayuscula pero usando snake_case

GRAVITY_EARTH = 9.8


# listas => ArrayList => list

# declaracion de list sin tipo
lista: list = ["hola",10,3.3]

# declaracion de list con tipo
lista1: list[int] = [1,2,3,4,5]

# metaprogramacion => (ver lo que se esta programando)
# type es una funcion que devuelve la clase a la que pertenece el objeto o dato
print(type(lista))

# metodos basicos de listas

# AGREGAR
lista3: list[int] = []

# append => agrega al final de la lista el elemento
lista3.append(3)

# pop => elimina el elemento del final de la lista(no recibe parametros) y lo devuelve
# final_number: int = lista3.pop()
# print(final_number + 3)

# insert => recibe el indice y valor en donde se va a insertar
lista3.insert(0,-1)

print(lista3) # [-1,3]

# remove => elimina el primer valor que encuentra recibe un parametro
# si no lo encuentra lanza error

lista3.remove(3)
print(lista3)

# la funcion len
# que hace? => devuelve el tamaño de la estructura de datos
# .length

print(len([1,2,3,4,5])) # 5


# como recorrer una lista?

# for nombre in coleccion:
for valor in [1,2,3,4,5]:
    print(f"el valor es: {valor}")


# vamos a hacer un for normal
lista4 = [1,2,3,4,5]

# range es una funcion que puede recibir 1 o 2 o hasta 3 parametros
# range(valor_inicial=0, valor_final, incremento=1)
# for(int i = valor_inicial; i < valor_final; i += incremento)
# valor_final = 10
# 9

for i in range(1,11,2):
    print(i) # 0 1 2 3 4 5 6 7 8 9
    # 1 3 5 7 9 



for i in range(len(lista4)):
    print(f"indice {i}, valor {lista4[i]}")


# sort sortear un arreglo
lista5: list[int] = [5,4,3,2,1]
lista5.sort()
print(lista5)

# count => contar x elemento en el arreglo


lista6: list = ["diego", "diego","diego", 1, 2 ,3 ,5.4]

print(lista6.count("diego"))

# reverse => voltea la lista
lista6.reverse()
print(lista6)

# extend => extiende la lista con otra lista
lista8 = [1,2,3,4]
lista9 = [5,6,7,8,9]
lista8.extend(lista9)
print(lista8)


# clear => borra todo lo que tenga la lista
lista10 = [1,2,3,4,5]
lista10.clear()
print(lista10)

# index => busca x elemento y te devuelve el indice donde se encuentra
# si no encuentra ese x elemento devuelve un error

lista11 = [1,2,3,4,5]
        #  0 1 2 3 4
print(lista11.index(5))


# slicing
#          0 1 2 3 4
lista12 = [1,2,3,4,5]

lista13 = lista12[::2]
print(lista13) # [1,3,5]

# haga un script que voltee una lista pero sin utilizar .reverse ni slicing
# lo mismo para el count, index

# cual numero quieres saber que tantas veces esta dentro de la lista
n = int(input("cual numero?"))

lista = [1,2,3,4,5]
# ## ###

print(f"{n} aparece tantas veces...")



# index que numero quieres saber el indice

