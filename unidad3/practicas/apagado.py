import subprocess
from datetime import datetime, timedelta
from math import ceil

ahora = datetime.now()
hora_apagado = ahora.replace(hour=22, minute=0, second=0, microsecond=0)

if hora_apagado <= ahora:
    hora_apagado += timedelta(days=1)

segundos = ceil((hora_apagado - ahora).total_seconds())

subprocess.run(["shutdown", "/s", "/t", str(segundos)], check=True)
print(f"Apagado programado para el {hora_apagado:%d/%m/%Y a las %H:%M}.")