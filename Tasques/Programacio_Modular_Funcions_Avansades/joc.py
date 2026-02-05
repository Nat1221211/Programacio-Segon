# Arxiu: joc.py
# Autor: Bernat Puig Casals
# Data: 2 de Febrer de 2026
# Descripcio:
# Creem el programa principal del joc de preguntes.

# Moduls
import utilitats
import estadistiques

# Imports Externs
import os


def Demanar(text, opcions = None):
    utilitats.ClearScreen()
    if opcions == None:
        res = ""
        while res == "":
            try:
                res = input(text)
            except ValueError:
                print("Ha ocurregut un error...")
        return res
    else:
        res = 0
        while res not in range(1, len(opcions)+1):
            utilitats.ClearScreen()
            count = 1
            for i in opcions:
                print(f"{count} -> {i}")
                count += 1
            try:
                res = int(input(text))
                if res not in range(1, len(opcions)+1):
                    print("Digues un numero dels mostrats...")
                    input("Presiona per a continuar...")
                else:
                    sel = opcions[res -1]
                    print(f"Ha seleccionat la dificultat {sel}.")
                    input("Presiona per a continuar...")
                    return sel
            except ValueError:
                print("Ha ocurregut un error, digues un numero dels mostrats...")
                input("Presiona per a continuar...")       

def main():
    print("!! - Joc de Preguntes - !!")
    nom = Demanar("Digues el teu nom: ")
    dif = Demanar("Digues un dels numeros mostrats: ", ["Facil", "Mitja", "Difiçil"])
    preg = utilitats.CarregarPreguntes(dif)
    punts = utilitats.FerPreguntes(preg)
    utilitats.AfegirRanking(nom, punts)
    ranks = utilitats.LlegirRanking()
    utilitats.MostrarRankingOrdenat(ranks)
    estadistiques.AfegirJugadors(nom, dif, punts)
    estadistiques.LlegirJugadors()

if __name__ == "__main__":
    main()