# Arxiu: joc.py
# Autor: Bernat Puig Casals
# Data: 2 de Febrer de 2026
# Descripcio:
# Creem el programa principal del joc de preguntes.

# Moduls
import utilitats

# Imports Externs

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
        

def CarregarPreguntesiRespostes():
    print()

def Questionary(questions, answers):
    punts = 0
    error = True
    for i in range(len(questions)):
        while error == True:
            error = False
            utilitats.ClearScreen()
            print(questions[i])
            try:
                res = int(input("Quin creus que és el resultat? Diguel en numeros...\n"))
                if res != answers[i]:
                    print("Resposta Fallida...")
                else:
                    print("Has encertat la resposta !!")
                    punts += 1
                input("Presiona pèr a continuar...")
            except ValueError:
                print("Ha ocurregut un error... Digues el numero en numeros...")
                error = True
                input("Presiona per a continuar...")
    return punts

def CalcularPuntuacio(punts, preguntes):
    puntuacio = (punts / len(preguntes)) * 10
    return puntuacio


def main():
    print("!! - Joc de Preguntes - !!")
    nom = Demanar("Digues el teu nom: ")
    dif = Demanar("Digues un dels numeros mostrats: ", ["Facil", "Mitja", "Difiçil"])
    preg, resp = CarregarPreguntesiRespostes()
    punts = Questionary(preg, resp)
    puntuacio = CalcularPuntuacio(punts, preg)

if __name__ == "__main__":
    main()