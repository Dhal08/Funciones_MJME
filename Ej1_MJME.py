import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Melany")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLACK + "- Ejercicio 1 ")
# ----------------------------------------------------------------

def Saludo():
    print("¡Hola amiga!")

# Llamamos la funcion
Saludo()

# ----------------------------------------------------------------