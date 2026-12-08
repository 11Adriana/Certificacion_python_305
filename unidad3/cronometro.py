from datetime import datetime,timedelta
ahora = datetime.now()
hora_apagado = ahora.replace(hour=22,minute=0,second=0,microsecond=0)

if hora_apagado <= ahora:
    hora_apagado += timedelta(days=1)
segundos = int((hora_apagado - ahora ).total_seconds())

horas = segundos//3600
minutos = (segundos%3600)//60
print(f"\nfaltan {segundos}, segundos")
print(f"\nfaltan {horas}, horas")
print(f"\nfaltan {minutos}, minutos")

