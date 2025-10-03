# Diccionarios
# Un diccionario es una colección desordenada, modificable e indexada de pares clave-valor.
# En Python, los diccionarios se definen utilizando llaves {}.
from typing import Dict, Union

persona: Dict[str, Union[str, int, bool, Dict[str, str]]] = {
  "nombre": "taype",
  "edad": 13,
  "es_estudiante": False,
  "sociales": {
    "twitter": "hola"
  }
}

print(persona)
# sociales = persona["sociales"]
# if isinstance(sociales, dict):
#     print(sociales["twitter"])

# del persona["edad"]
# print(persona)

# estudiante = persona.pop("es_estudiante")
# print(estudiante)

# print(persona.keys())