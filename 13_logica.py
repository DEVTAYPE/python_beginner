def saber_indice(numbers: list[int], goal: int) -> list[int] | None:
  # print(numbers)
  
  
  for idx, num in enumerate(numbers):  
    for idx2, val in enumerate(numbers):
      if idx2 != idx and idx2 > idx:
        if num + val == goal:
          return [idx, idx2]
    
    
    
  
print(saber_indice(goal=2, numbers=[1, 2, 3, 4, 5, 1]))

# def saber_idx(numbers: list[int], goal: int) -> list[int] | None:
#   indices = [idx for idx, num in enumerate(numbers) if num == goal]
  
#   return indices

# print(saber_idx(goal=4, numbers=[0, 1, 2, 2, 0, 3, 4, 5, 1]))