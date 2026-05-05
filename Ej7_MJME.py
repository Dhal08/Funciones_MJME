import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Melany")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLACK + "- Ejercicio 7 ")
# ----------------------------------------------------------------

def Cuadrado_Lista(*Numeros):
    Lista = []
    for i in Numeros:
        Lista.append(i**2)
    return Lista

# Llamar la función y mostrar el resultado

print(Cuadrado_Lista(1, 2, 3, 4, 5))

# ----------------------------------------------------------------