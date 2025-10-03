def sumar_pares(*numbers: int) -> int:
  # print(numbers)
  
  suma = sum(num for num in numbers if num % 2 == 0)
  return suma
  
# sumar_pares(1, 2, 3, 4)

print(sumar_pares(2,3, 2))
print(sumar_pares(*[1, 2, 3,4]))