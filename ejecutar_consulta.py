#Creo la Base de datos llamada 'inventario.db' en esta funcion
#Ademas ejecuta comandos SQL

import sqlite3
import colorama_funciones
from registro_log import registrar_log
from config import RUTA_DB

def ejec_consulta(sql, parametros = (), traer_datos = False):
    conexion = None
    try:
        conexion = sqlite3.connect(RUTA_DB)
        cursor = conexion.cursor()
        cursor.execute(sql, parametros)

        if traer_datos:
            return cursor.fetchall()

        conexion.commit()
        registrar_log("INFO","La Base de Datos se conecto exitosamente")
        return cursor.rowcount
    except sqlite3.Error as error:
        colorama_funciones.mostrar_error(f"Error en la base de datos:{error}")
        registrar_log("ERROR", f"Base de datos:{error}")
        return [] if traer_datos else 0
    finally:
        if conexion:
            conexion.close()
        