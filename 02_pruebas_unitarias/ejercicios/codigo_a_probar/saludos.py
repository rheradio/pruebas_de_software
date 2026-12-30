from datetime import datetime

def saludo():
    if datetime.now().hour < 14:
        return "Buenos días"
    return "Buenas tardes"
