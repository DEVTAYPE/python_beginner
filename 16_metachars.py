# Meta caracteres

import re

# (.) coincide con todo, menos una nueva linea


# texto = "Hala hela"
# pattern = r"h.la"

# found = re.findall(pattern, texto, flags=re.IGNORECASE)

# print(found)


# texto = "Hola. como estas?."
# pattern = r"\."

# print(re.findall(pattern, texto))

# \d coincide con cualquier numero

# texto = "My phone number is: 2333112 33 232"
# pattern = r"\d"
# pattern2 = r"\d{2, 5}"

# print(re.findall(pattern, texto))
# print(re.findall(pattern2, texto))

# """ 
# NUM PERUANA CON +51 987654321
# """

# texto = "My phone number is: +51 987654321"
# pattern = r"\+51 \d{9}"

# print(re.search(pattern, texto))
# print(re.search(pattern, texto).group())


# \w coincide con cualquier caracter alfanumerico (letras y numeros) y el guion bajo _

# texto = "esto es mi email: juan_tay_21@gmail.com"
# pattern = r"\w"

# print(re.findall(pattern, texto, flags=re.IGNORECASE))

# \s : Espacio en blanco, tabulacion salto delinea

# pattern2 = r"\s"
# print(len(re.findall(pattern2, texto)))

# ^ : Coincide con el principio de una cadena

# username = "ju#an_taype"
# pattern = r"^\w{2}"

# valid = re.search(pattern, username)
# print(valid)

# if(valid): 
#   print("es_Valido")
# else: 
#   print("no es_Valido")
  

# code_country = "+433334"
# pattern = r"^\+\d{2,3}$" # coincide con + seguido de 2 a 3 números

# valid = re.search(pattern, code_country)

# print("Es válido") if valid else print("No es válido")


# email = "juan3#@gmail.com"
# pattern = r"\w+@gmail.com"

# valid = re.search(pattern, email)

# if valid: print("Es valid")
# else: print("no Es valid")

# \b : coincide final y principio

# text = "casa cosa casado cazar"
# pattern = r"\bc.sa\b"

# matches = re.findall(pattern, text)
# print(matches)


# | : or , concidir con una u otra

text = "Platano, manzana, palta"
pattern = r"platano|palta"

# matches = re.search(pattern, text, flags=re.IGNORECASE)
matches = re.findall(pattern, text, flags=re.IGNORECASE)

print(matches)

# if matches:
#   print(matches.group())