import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Melany")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLACK + "- Ejercicio 3 ")
# ----------------------------------------------------------------

def Factorial(Numero):
    Resultado = 1
    for i in range(Numero):
        Resultado *= i+1
    return Resultado
    
# Llamamos a la función y mostramos el resultado

print(Factorial(5))

# ----------------------------------------------------------------