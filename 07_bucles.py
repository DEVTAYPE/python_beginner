# BUCLE WHILE

# contador = 0

# while contador <= 5:
#   print("Hola: ", contador)
#   contador += 1


# contador = 1
# while contador <= 10:
#   print("num: ", contador)
  
#   if(contador == 7):
#     break
  
#   contador += 1

# contador = 0

# while contador <= 10:
#   contador += 1
  
#   if(contador % 2 != 0):
#     continue

#   print("num par: ", contador)

# contador = 1

# while contador < 6:
#   print(contador)
#   contador += 1
# else:
#   print("El bucle ha terminado")

numero = -1

while numero < 0:
  try:
    numero = int(input('Ingrese un numero positivo: '))
    
    if numero < 0:
      print('Debe ingresar un numero positivo')
    
  except:
    print('Debe ingresar un número.')
  
  
print("El bucle ha terminado")