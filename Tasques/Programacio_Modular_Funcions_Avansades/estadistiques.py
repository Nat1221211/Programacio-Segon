# Arxiu: joc.py
# Autor: Bernat Puig Casals
# Data: 2 de Febrer de 2026
# Descripcio:
# Creem el modul d'estadistiques del joc de preguntes.
import utilitats

import os

def AfegirJugadors(nom, dific, punts):
    try:
        basepath = os.path.dirname(__file__)
        ruta = os.path.join(basepath, "data", "jugadors.csv")
        
        if os.path.exists(ruta):
            dades = [] 
            with open(ruta, "r", encoding="utf-8") as jugadors:
                salt = True
                for linia in jugadors:
                    if salt == True:
                        salt = False
                        continue
                    dades.append(linia.strip().split(","))

        with open(ruta, "w", encoding="utf-8") as jugadors:
                novaesta = False
                jugadors.write("nom,dificultat,partides,victories,derrotes\n")
                for conjunt in dades:
                    if conjunt[1] not in ["Facil", "Mitja", "Difiçil"]:
                        conjunt[1] = "Facil"
                    if nom == conjunt[0] and dific == conjunt[1]:
                        conjunt[2] = int(conjunt[2])
                        conjunt[3] = int(conjunt[3])
                        conjunt[4] = int(conjunt[4])

                        conjunt[2] += 1
                        if punts >= 5:
                            conjunt[3] += 1
                        else:
                            conjunt[4] += 1
                        novaesta = True

                    jugadors.write(f"{conjunt[0]},{conjunt[1]},{conjunt[2]},{conjunt[3]},{conjunt[4]}\n")
                if novaesta == False:
                    conjunt = [nom, dific, 1, 0, 0]
                    if punts >= 5:
                        conjunt[3] += 1
                    else:
                        conjunt[4] += 1
                    jugadors.write(f"{conjunt[0]},{conjunt[1]},{conjunt[2]},{conjunt[3]},{conjunt[4]}\n")
    except ValueError:
        print("No s'ha trobat el fitxer jugadors.csv...")

def LlegirJugadors():
    try:
        basepath = os.path.dirname(__file__)
        ruta = os.path.join(basepath, "data", "estadistiques.csv")

        with open(ruta, "w", encoding="utf-8") as estats:
            estats.write("nom,dificultat,partides,victories,derrotes,percentatge\n")
        
        basepath = os.path.dirname(__file__)
        ruta = os.path.join(basepath, "data", "jugadors.csv")
        with open(ruta, "r", encoding="utf-8") as jugadors:
            if ruta.endswith(".csv"):
                csv = True
            for linia in jugadors:
                if csv == True:
                    csv = False
                    continue
                saltar = utilitats.SaltarLinia(linia, 5)
                if saltar == True:
                    continue
                AfegirEstadistiques(linia)
    except ValueError:
        print("No s'ha trobat el fitxer jugadors.csv...")

def AfegirEstadistiques(linia):
    try:
        basepath = os.path.dirname(__file__)
        ruta = os.path.join(basepath, "data", "estadistiques.csv")

        with open(ruta, "a", encoding="utf-8") as estats:
            camps = linia.strip().split(",")
            camps[2] = int(camps[2])
            camps[3] = int(camps[3])
            camps[4] = int(camps[4])
            percent = round(float(((camps[3]) / (camps[2])) * 100), 2)

            estats.write(f"{camps[0]},{camps[1]},{camps[2]},{camps[3]},{camps[4]},{percent}%\n")
    except FileNotFoundError:
        print("Ha ocurregut un error...")


def main():
    print("!! - Joc de Preguntes - !!")

if __name__ == "__main__":
    main()