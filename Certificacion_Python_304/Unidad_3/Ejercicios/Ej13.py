from datetime import datetime

m=datetime.now()
t=m.strftime("%d/%m/%Y a las %H:%M:%S")

print(f"Programa ejecutado el {t}")