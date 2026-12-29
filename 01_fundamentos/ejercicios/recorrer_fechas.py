from datetime import date, timedelta

fecha = date(2024, 2, 28)
while fecha <= date(2024, 3, 1):
    print(fecha.day, fecha.month, fecha.year, fecha.weekday())
    fecha = fecha + timedelta(days=1)
