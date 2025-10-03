# Classes in python

# class Coche:
#   # Atributo de clase
#   tipo = 'Vehículo de cuatro ruedas'

#   marca = ''
  
#   # Método
#   def __init__(self, marca: str):
#     self.marca = marca
  
#   def arrancar(self):
#     print(f"El coche {self.marca} ha arrancado.")
  
# toyota = Coche(marca='Toyota')

# toyota.arrancar()
# print(toyota.marca)

# Crear clase para llamar a la AI de OpenAI y deepSeek

class API:
  
  def __init__(self, *args, **kwargs):
      print('Args:', args)
      print('Kwargs:', kwargs)
      super(API, self).__init__(*args, **kwargs)
  
  
  
API(1, 2, 3, nombre='Juan', edad=30)