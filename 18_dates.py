# FECHAS Y HORAS EN PYTHON

from datetime import datetime, timedelta
# import locale

# locale.setlocale(locale.LC_TIME, 'es_')

# OBTENER FECHA Y HORA ACTUAL
print(datetime.now())

# FECHA ESPECIFICA
data_especifica = datetime(2025, 6, 9)
print(data_especifica)

# FORMATEAR FECHAS
#  strftime

# format_date = data_especifica.strftime('%d/%m/%y')
format_date = data_especifica.strftime('%d - %m - %y')
print(format_date)

# OPERACIONES CON FECHAS

yesterday = datetime.now() - timedelta(days=2)
print(yesterday)

tomorrow = datetime.now() + timedelta(days=2)
print(tomorrow)

#  COMPOENTES INDIVDUALES

year = datetime.now().year

print(year)

# CALCULAR DIFERENCIA ENTRE 2 FECHAS

fecha1 = datetime.now()
fecha2 = datetime(2025, 6, 9)

diferencia = fecha1 - fecha2

print(diferencia)