from datetime import datetime
fecha = datetime(2026,11,9,14,30)
print(fecha.strftime("%Y-%m-%d %H:%M"))
print(f"IMPRIMEME EL DIA DE LA SEMANA: {fecha.weekday()}")