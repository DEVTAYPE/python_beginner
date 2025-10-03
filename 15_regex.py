# expresiones regulares

""" 
Por que aprender

eso diferencia px

- Búsqueda avanzada
- Validación de datos
- Extracción de información

- Manipulación de textos
"""

# Importar como primer paso
import re

# Crear un patrón
# pattern = "Hola"

# texto
# texto = "Hola mundo Hola"

# utilizar re

# result = re.search(pattern, texto)
# result = re.search(pattern.lower(), texto.lower())
# result = re.search(pattern, texto)

# if result:
#   print(result.group())
#   print(result.start())
#   print(result.end())

# Todas las coincidencias

# matches = re.findall(pattern, texto)
# print(matches)

# text = "Esto Esqo es un ejemplo"
# pattern = "Es.o"

# matches = re.findall(pattern, text)

# print(matches)
# print(len(matches))
# print(matches.count)

# iter

# text = "Hola estoy escribiendo un texto de y solo eso, y nuevamente hola y cha"
# pattern = "y"

# matches = re.finditer(pattern, text)

# for match in matches:
#   print(f"grupo: {match.group()} - {match.start()} - {match.end()}")

# MODIFICADORES

# matches2 = re.finditer(pattern, text, re.IGNORECASE)
# for match in matches2:
#   print(f"grupo: {match.group()} - {match.start()} - {match.end()}")


# SUB

texto = "Hola gentita, hola a todos"
pattern = "hola"
replacement = "hello"

new_text = re.sub(pattern, replacement, texto, flags= re.IGNORECASE)
print(new_text)
