from colorama import Fore,Style,init,Back
import colorama_funciones
import crud

def mostrar_menu():
    while True:
        print(Fore.CYAN + "="*40 + Style.RESET_ALL)
        print(Fore.BLUE + Style.BRIGHT +"Sistema de gestión básica de productos" + Style.RESET_ALL)
        print(Fore.CYAN + "="*40 + Style.RESET_ALL)
        print(Fore.YELLOW +"1. Agregar producto\n2. Mostrar todos los productos\n3. Buscar producto\n4. Eliminar producto\n5. Actualizar Producto\n6. Reporte de stock bajo\n0. Salir" + Style.RESET_ALL)
        opc = input("Ingresar una opcion del 0 al 6:").strip()
        match opc:
            case "1":
                crud.agregar_producto()
            case "2":
                crud.ver_productos()
            case "3":
                id_prod = input("Ingresar el id del producto a buscar:")
                prod_busc = crud.obtener_producto_por_id(id_prod)
                if prod_busc:
                    crud.mostrar_tabla([prod_busc])
                else:
                    colorama_funciones.mostrar_aviso("Producto no encontrado.")
            case "4":
                crud.eliminar_producto()
            case "5":
                crud.actualizar_producto()
            case "6":
                crud.reporte_stock_bajo()
            case "0":
                break
            case _:
                colorama_funciones.mostrar_error("Opcion incorrecta")