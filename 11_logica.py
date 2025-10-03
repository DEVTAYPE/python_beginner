MR_FANTASTIC = 'R'
JOHNNY_STOR = 'J'

# def validar_alianza(cadena:str) -> bool:
#   fantastic_count = 0
#   antorcha_count = 0
  
#   for letra in cadena:
#     if letra.upper() in [MR_FANTASTIC, JOHNNY_STOR]:
#       if letra.upper() == MR_FANTASTIC:
#         fantastic_count += 1
#       else:
#         antorcha_count += 1
#     else:
#       continue
  
#   print(f"Fantastic: {fantastic_count}, Johnny: {antorcha_count}")
    
#   if(fantastic_count == antorcha_count):
#     return True
#   else:
#     return False
  
  
# print(validar_alianza("Esto es un texto para determinar la alianza XD JAJAJA"))
# print(validar_alianza("Esto es un texto"))

# def validar_alianza_2(cadena:str) -> bool:
#   texto_nuevo: str = cadena.upper()
  
#   count_r = texto_nuevo.count(MR_FANTASTIC)
#   count_J = texto_nuevo.count(JOHNNY_STOR)
  
#   print(f"count_r: {count_r}")
#   print(f"count_j: {count_J}")
  
#   return count_r == count_J


# print(validar_alianza_2("RR JJ"))
# print(validar_alianza_2("RRr JJ sa"))