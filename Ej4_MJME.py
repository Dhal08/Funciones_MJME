import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Melany")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLACK + "- Ejercicio 4 ")
# ----------------------------------------------------------------

def CalculoIva(Amount, porciento):
    return Amount + (Amount*porciento/100)

# Llamamos a la funcion y mostramos el resultado

print(CalculoIva(1000, 10))

# ----------------------------------------------------------------