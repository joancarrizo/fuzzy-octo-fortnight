from colorama import Fore,init,Style

def mostrar_exito(texto):
    print(Fore.GREEN + f"✔ {texto}")

def mostrar_error(texto):
    print(Fore.RED + f"✘ {texto}")

def mostrar_aviso(texto):
    print(Fore.YELLOW + f"! {texto}")

def mostrar_titulo(texto):
    print()
    print(Fore.MAGENTA + Style.BRIGHT + f"==== {texto} ====")