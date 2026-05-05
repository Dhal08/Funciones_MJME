import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Melany")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLACK + "- Ejercicio 5 ")
# ----------------------------------------------------------------

def Area_Circulo(Radio):
    pi = 3.1415
    return pi*Radio**2

def Volumen_Cilindro(Radio, Altura):
    return Area_Circulo(Radio)*Altura

# Llamar la función y mostrar el resultado

print(Volumen_Cilindro(3,5))

# ----------------------------------------------------------------