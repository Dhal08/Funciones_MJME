import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Melany")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLACK + "- Ejercicio 11 ")
# ----------------------------------------------------------------

def Conteo_Palabras(Texto):
    Texto = Texto.split()
    Palabras = {}
    for i in Texto:
        if i in Palabras:
            Palabras[i] += 1
        else:
            Palabras[i] = 1
    return Palabras

def Repetidas(Palabra):
    Maximas_Palabras = ''
    Maxima_Frecuencia = 0
    for Palabra, Frecuencia in Palabra.items():
        if Frecuencia > Maxima_Frecuencia:
            Maximas_Palabras = Palabra
            Maxima_Frecuencia = Frecuencia
    return Maximas_Palabras, Maxima_Frecuencia

Texto = 'Como quieres que te quiera si el que quiero que me quiera no me quiere como quiero que me quiera'
print(Conteo_Palabras(Texto))

# ----------------------------------------------------------------