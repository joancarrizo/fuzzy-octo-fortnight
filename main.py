import registro_log
import crear_tabla
import ejecutar_consulta
import menu


sql = crear_tabla.crear_tabl()
ejecutar_consulta.ejec_consulta(sql)
registro_log.registrar_log("INFO","Tabla 'productos' se ha creado.")
menu.mostrar_menu()
