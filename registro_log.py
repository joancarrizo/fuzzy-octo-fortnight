from datetime import datetime
from config import RUTA_LOG

def registrar_log(nivel, msj):
    fecha_hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    linea = f"{fecha_hora} | {nivel} | {msj}\n"
    with open(RUTA_LOG,"a",encoding="utf-8") as archivo:
        archivo.write(linea)