import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Melany")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLACK + "- Ejercicio 10 ")
# ----------------------------------------------------------------

def Convertir_a_Decimal(Numero):
    Numero = list(Numero)
    Numero.reverse()
    Decimal = 0
    for i in range(len(Numero)):
        Decimal += int(Numero[i]) * 2 ** i
    return Decimal

def Convertir_a_Binario(Numero):
    Binario = []
    while Numero > 0:
        Binario.append(str(Numero % 2))
        Numero //= 2
    Binario.reverse()
    return ''.join(Binario)

# Llamar la funcion y mostramos los resultados

print(Convertir_a_Decimal('10110'))
print(Convertir_a_Binario(22))

# ----------------------------------------------------------------