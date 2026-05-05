import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Melany")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLACK + "- Ejercicio 6 ")
# ----------------------------------------------------------------

def Media(*Lista):
    return sum(Lista)/len(Lista)

# Llamar la funcion y mostrar el resultado

print(Media(1, 2, 3, 4, 5))

# ----------------------------------------------------------------