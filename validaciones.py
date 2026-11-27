import colorama_funciones

def pedir_texto(mensaje,obligatorio=True, actual=None):
    while True:
        if actual is not None:
            texto = input(f"{mensaje} [{actual}]:").strip()
            if texto == "":
                return actual
            return texto

        texto = input(f"{mensaje}:").strip()
        if texto == "" and obligatorio:
            colorama_funciones.mostrar_error("Este campo no puede estar vacio")
            continue
        return texto

def pedir_entero(mensaje, actual=None):
    while True:
        if actual is not None:
            texto = input(f"{mensaje} [{actual}]: ").strip()
            if texto == "":
                return actual
        else:
            texto = input(f"{mensaje}: ").strip()

        try:
            numero = int(texto)
            if numero < 0:
                colorama_funciones.mostrar_error("El numero no debe ser negativo.")
                continue
            return numero
        except ValueError:
            colorama_funciones.mostrar_error("Ingresar numero entero valido (ej: 1,2,3,4).")

def pedir_decimal(mensaje, actual=None):
    while True:
        if actual is not None:
            texto = input(f"{mensaje} [{actual}]: ").strip()
            if texto == "":
                return actual
        else:
            texto = input(f"{mensaje}: ").strip()

        try:
            numero = float(texto.replace(",", "."))
            if numero < 0:
                colorama_funciones.mostrar_error("El número no puede ser negativo.")
                continue
            return numero
        except ValueError:
            colorama_funciones.mostrar_error("Ingresar numero decimal valido (ej: 3.43).")

def confirmar(mensaje:str) -> bool:
    respuesta = input(f"{mensaje} (s/n): ").strip().lower()
    return respuesta == "s"