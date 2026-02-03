# Arxiu: joc.py
# Autor: Bernat Puig Casals
# Data: 2 de Febrer de 2026
# Descripcio:
# Creem el modul d'estadistiques del joc de preguntes.
import utilitats


def LlegirJugadors():
    try:
        ruta = "Programes/Programacio-Segon/Tasques/Programacio_Modular_Funcions_Avansades/data/jugadors.csv"
        with open(ruta, "r", encoding="utf-8") as jugadors:
            if ruta.endswith(".csv"):
                csv = True
            for linia in jugadors:
                if csv == True:
                    csv = False
                    continue
                saltar = utilitats.SaltarLinia(linia, 4)
                if saltar == True:
                    continue
                # Cridar funcio afegir/crear estadistiques.csv
                # Linia per jugador amb
                # nom, partides, victòries, derrotes, percentatge (amb 2 decimals)
                AfegirEstadistiques(linia)
    except ValueError:
        print("No s'ha trobat el fitxer jugadors.csv...")

def AfegirEstadistiques(linia):
    try:
        camps = linia.strip().split(",")
        percent = round(float(int(camps[2]) / int(camps[1]) * 100), 2)
        ruta = "Programes/Programacio-Segon/Tasques/Programacio_Modular_Funcions_Avansades/data/estadistiques.txt"
        with open(ruta, "a", encoding="utf-8") as jugadors:
            jugadors.write(f"\n{camps[0]}, {camps[1]}, {camps[2]}, {camps[3]}, {percent}%")
    except ValueError:
        print("No s'ha trobat el fitxer estadistiques.csv...")


def main():
    print("!! - Joc de Preguntes - !!")

if __name__ == "__main__":
    main()