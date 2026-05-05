import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Melany")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLACK + "- Ejercicio 9 ")
# ----------------------------------------------------------------

def Maximo_Comun_Divisor(Num1, Num2):
    Resta = 0
    while(Num2 > 0):
        Resta = Num2
        Num2 = Num1 % Num2
        Num1 = Resta
    return Num1

def Minimo_Comun_Multiplo(Num1, Num2):
    if Num1 > Num2:
        Mayor = Num1
    else:
        Mayor = Num2
    while (Mayor % Num1 != 0) or (Mayor % Num2 != 0):
        Mayor += 1
    return Mayor

# Llamar la función y mostramos el resultado

print(Minimo_Comun_Multiplo(12,6))
print(Maximo_Comun_Divisor(36,54))

# ----------------------------------------------------------------