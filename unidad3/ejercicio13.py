from datetime import datetime

momento = datetime.now()
texto = momento.strftime("%d/%m/%Y a las %H:%M:%S")

print(f"Programa ejecutado el {texto}")