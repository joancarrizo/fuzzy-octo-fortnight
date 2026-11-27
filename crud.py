import colorama_funciones
from colorama import Fore, Style, init
import ejecutar_consulta
import validaciones
from registro_log import registrar_log

def mostrar_tabla(productos):
    if not productos:
        colorama_funciones.mostrar_aviso("No hay productos para mostrar.")
        return

    encabezado = (f"{"ID":<4}"
                  f"{'NOMBRE':<22}"
                  f"{'CANTIDAD':<12}"
                  f"{'PRECIO':<14}"
                  f"{'CATEGORIA':<18}"
                  f"{'DESCRIPCION':<25}"
                )
    print(Fore.CYAN + Style.BRIGHT + encabezado + Style.RESET_ALL)
    print(Fore.CYAN + "-" * 85 + Style.RESET_ALL)

    for producto in productos:
        id, nombre, descripcion, cantidad, precio, categoria = producto
        print(
            f"{id:<4}"
            f"{nombre[:21]:<22}"
            f"{cantidad:<12}"
            f"${precio:<13.2f}"
            f"{(categoria or '')[:17]:<18}"
            f"{(descripcion or '')[:24]:<25}"
        )

    print(Fore.CYAN + "-" * 85 + Style.RESET_ALL)
    print(f"Total: {len(productos)} producto(s)")

def obtener_producto_por_id(id_producto):
    resultado = ejecutar_consulta.ejec_consulta(
        "SELECT * FROM productos WHERE id = ?", (id_producto,), traer_datos=True
    )
    return resultado[0] if resultado else None

def agregar_producto():
    colorama_funciones.mostrar_titulo("AGREGAR PRODUCTO")
    nombre = validaciones.pedir_texto("Nombre")
    descripcion = validaciones.pedir_texto("Descripción (opcional)", obligatorio=False)
    cantidad = validaciones.pedir_entero("Cantidad")
    precio = validaciones.pedir_decimal("Precio")
    categoria = validaciones.pedir_texto("Categoría (opcional)", obligatorio=False)

    sql = """
        INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria)
        VALUES (?, ?, ?, ?, ?)
    """

    filas = ejecutar_consulta.ejec_consulta(sql,(nombre, descripcion, cantidad, precio, categoria))
    if filas > 0:
        colorama_funciones.mostrar_exito(f"Producto '{nombre}' agregado correctamente.")
        registrar_log("INFO", f"Producto registrado: {nombre} (cant: {cantidad}, precio: {precio})")

def ver_productos():
    colorama_funciones.mostrar_titulo("LISTADO DE PRODUCTOS")
    productos = ejecutar_consulta.ejec_consulta("SELECT * FROM productos ORDER BY id", traer_datos=True)
    mostrar_tabla(productos)
    registrar_log("INFO", "Se consultó el listado de productos.")

def actualizar_producto():
    colorama_funciones.mostrar_titulo("ACTUALIZAR PRODUCTO")
    ver_productos()
    id_producto = validaciones.pedir_entero("ID del producto a actualizar")
    producto = obtener_producto_por_id(id_producto)

    if producto is None:
        colorama_funciones.mostrar_error(f"No existe un producto con ID {id_producto}.")
        registrar_log("ERROR","No se encontro el ID pedido.")
        return

    _, nombre, descripcion, cantidad, precio, categoria = producto

    colorama_funciones.mostrar_aviso("Presioná Enter para mantener el valor actual.")
    nuevo_nombre = validaciones.pedir_texto("Nombre", actual=nombre)
    nueva_descripcion = validaciones.pedir_texto("Descripción", actual=descripcion or "")
    nueva_cantidad = validaciones.pedir_entero("Cantidad", actual=cantidad)
    nuevo_precio = validaciones.pedir_decimal("Precio", actual=precio)
    nueva_categoria = validaciones.pedir_texto("Categoría", actual=categoria or "")

    sql = """
        UPDATE productos
        SET nombre = ?, descripcion = ?, cantidad = ?, precio = ?, categoria = ?
        WHERE id = ?
    """
    filas = ejecutar_consulta.ejec_consulta(sql, (nuevo_nombre, nueva_descripcion, nueva_cantidad, nuevo_precio, nueva_categoria, id_producto))
    if filas > 0:
        colorama_funciones.mostrar_exito("Producto actualizado correctamente.")
        registrar_log("INFO", f"Producto actualizado: ID {id_producto} ({nuevo_nombre})")

def eliminar_producto():
    colorama_funciones.mostrar_titulo("ELIMINAR PRODUCTO")
    ver_productos()
    id_producto = validaciones.pedir_entero(Fore.YELLOW +"ID del producto a eliminar" + Style.RESET_ALL)
    producto = obtener_producto_por_id(id_producto)

    if producto is None:
        colorama_funciones.mostrar_error(f"No existe un producto con ID {id_producto}.")
        return

    mostrar_tabla([producto])
    if not validaciones.confirmar("¿Seguro que querés eliminarlo?"):
        colorama_funciones.mostrar_aviso("Eliminación cancelada.")
        return

    filas = ejecutar_consulta.ejec_consulta("DELETE FROM productos WHERE id = ?", (id_producto,))
    if filas > 0:
        colorama_funciones.mostrar_exito("Producto eliminado correctamente.")
        registrar_log("WARNING", f"Producto eliminado: ID {id_producto} ({producto[1]})")

def reporte_stock_bajo():
    colorama_funciones.mostrar_titulo("REPORTE DE STOCK BAJO" + Style.RESET_ALL)
    cant_lim = input(Fore.YELLOW + Style.BRIGHT+"Ingresar limite de stock:")

    sql = """
                SELECT * FROM productos WHERE cantidad <= ?
                ORDER BY cantidad
    """
    productos = ejecutar_consulta.ejec_consulta (sql, (cant_lim,), traer_datos=True)

    mostrar_tabla(productos)
