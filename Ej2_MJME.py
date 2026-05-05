import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Melany")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLACK + "- Ejercicio 2 ")
# ----------------------------------------------------------------

def Saludo_Persona(Nombre):
    print("¡Hola ", Nombre, "!")

# Llamamos la funcion

Saludo_Persona("Grace")

# ----------------------------------------------------------------