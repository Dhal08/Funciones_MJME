import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Melany")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLACK + "- Ejercicio 8 ")
# ----------------------------------------------------------------

def Cuadrado_Lista(*Numeros):
    Lista = []
    for i in Numeros:
        Lista.append(i**2)
    return Lista

def Calculos(*Numeros):
    Calcu = {}
    Calcu['La media es: '] = sum(Numeros)/len(Numeros)
    Calcu['La varianza es: '] = sum(Cuadrado_Lista(*Numeros))/len(Numeros)-Calcu['La media es: ']**2
    Calcu['La desviacion tipica es: '] = Calcu['La varianza es: ']**0.5
    return Calcu

# Llamar la funcion y mostramos los resultados

print(Calculos(2, 3, 4, 5, 1))

# ----------------------------------------------------------------