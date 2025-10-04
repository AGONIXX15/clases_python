


a: bool = 20 > 30
# computadores representan cualquier tipo de dato con bits

# bin es una funcion que convierte el numero a binario
print(bin(a))

# True 1
# False 0

# bit_count => cuenta cuantos bits estan en 1
print(a.bit_count())

# sistema binario
# 1 byte = 8 bits


# 00000001
# 00000011


string1 = "00000100"


valor = 0
for caracter in string1:
    valor = 2 * valor + int(caracter)
print(valor)


# representar un numero
# valor = base * numero_actual + valor
 # base 10
 # 0 1 2 3 4 5 6 7 8 9
 # base 2 => binario
 # 0 1
 
 # base 16
 # 0 1 2 3 4 5 6 7 8 9 A B C D E F
