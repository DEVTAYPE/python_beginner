# funciones

# def nombre_de_la_func(params: int):
#   print(params)
  
# nombre_de_la_func(2)

# def suma(num1: int, num2:int):
#   return num1 + num2

# print(suma(4, 5))
# print(suma(6, 5))
# print(suma(2, 5))
# print(suma(1, 5))
# print(suma(num2=3, num1=2))

# def saludar(nombre: str = "anónimo"):
#   print(f"Hola {nombre}")
  
# print(saludar())


# def restar(a: int, b: int) -> int:
#   """Resta dos números y devuelve el resultado."""
#   return a - b
# print(restar(10, 5))

# def describir(nombre: str, edad: int, sexo: str = "NOSE"):
#   print(f"Hola, mi nombre es {nombre}, tengo {edad} años y soy {sexo}")
  
# describir(edad=25, nombre="Juan")

# def sumar_nums(*args: int):
#   suma = 0
  
#   for numero in args:
#     suma += numero
    
#   print(f"La suma total es de {suma}")
  
  
# sumar_nums(2, 4, 6, 5, 6, 2, 4,3)


# def info_de(**vals: int | str | list[int]):
#   for clave, valor in vals.items():
#     print(f"{clave}: {valor}")
    
    
# info_de(name="juan", otro=2, arr=[1,2, 3])