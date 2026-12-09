from datetime import datetime
f= datetime(2026, 11, 9, 14, 30)
print(f.strftime("%Y-%m-%d %H:%M"))
print("Dia de la semana:", f.weekday())