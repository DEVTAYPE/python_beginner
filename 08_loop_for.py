# Bucles for

frutas = ["Manzana", "Pera", "Mandarina", "Plátano"]

# for fruta in frutas:
#   print(fruta)
  
# iterar sobre cualquier cosa que sea iterable

# nombre = "taype"
# for letra in nombre:
#   print(letra)


# Enumerate

# for idx, fruta in enumerate(frutas):
#   print(idx, fruta)


# Anidado

# letras = ['a', 'b', 'c']
# numbers = [1, 2, 3, 4]

# for letra in letras:
#   for n in numbers:
#     print(f"{letra} * {n}")


# animales = ["vaca", "perro", "dog", "gato", "cat"]

# for ani in animales:
#   if ani == "dog":
#     continue;
  
#   print(ani)

# for ani in animales:
#   if ani == "dog":
#     break;
  
#   print(ani)

# Compresión de listas

animales = ["vaca", "perro", "dog", "gato", "cat"]

# animales_uppercase = [ani.upper() for ani in animales]
# print(animales_uppercase)

# pares = [num for num in [1, 2, 3, 4, 5, 6, 7, 8] if num % 2 == 0]
# print(pares)