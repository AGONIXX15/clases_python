
# una tupla es una lista que no es modificable
tupla: tuple[int,str] = (1,"diego")

# count funciona igual que en las listas recibe x elemento y lo cuenta
print(tupla.count(1)) # 1

# index => busca x elemento y te devuelve el indice donde se encuentra
# si no encuentra ese x elemento devuelve un error
print(tupla.index("diego")) # 1

# acceder por indice a las tuplas
print(tupla[1])

# slicing

tupla2 = (1,2,3,4,5)
tupla3 = tupla2[::2]
print(tupla3)
a = (1,2,3,4,5)


