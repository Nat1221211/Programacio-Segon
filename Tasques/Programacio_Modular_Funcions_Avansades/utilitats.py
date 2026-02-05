# Arxiu: joc.py
# Autor: Bernat Puig Casals
# Data: 2 de Febrer de 2026
# Descripcio:
# Creem el modul d'utilitats del joc de preguntes.
import os

def ClearScreen():
    os.system("cls" if os.name == "nt" else "clear")

def CarregarPreguntes(dif):
    basepath = os.path.dirname(__file__)
        
    if dif == "Facil":
        ruta = os.path.join(basepath, "data", "preguntes_facil.txt")
    elif dif == "Mitja":
        ruta = os.path.join(basepath, "data", "preguntes_mitja.txt")
    elif dif == "Difiçil":
        ruta = os.path.join(basepath, "data", "preguntes_dificil.csv")

    questions = []
    try:
        with open(ruta, "r", encoding="utf-8") as fitxer:
            csv = False          
            if ruta.endswith(".csv"):
                csv = True
            for linia in fitxer:
                if csv == True:
                    csv = False
                    continue
                saltar = SaltarLinia(linia.strip(), 2)
                if saltar == True:
                    continue
                valors = linia.strip().split(",")
                questions.append(valors)
        return questions
    except ValueError:
        print(f"Ha ocurregut un error...")
    

def FerPreguntes(questions):
    punts = 0
    for i in range(len(questions)):
        error = True
        while error == True:
            error = False
            ClearScreen()
            print(questions[i][0])
            try:
                res = int(input("Quin creus que és el resultat? Diguel en numeros...\n"))
                if res != int(questions[i][1]):
                    print("Resposta Fallida...")
                else:
                    print("Has encertat la resposta !!")
                    punts += 1
                input("Presiona pèr a continuar...")
            except ValueError:
                print("Ha ocurregut un error... Digues el numero en numeros...")
                error = True
                input("Presiona per a continuar...")
    puntuacio = (punts / len(questions)) * 10
    return puntuacio

def AfegirRanking(nom, puntuacio):
    # crear si el document no existeix, i afegir la capaçalera (nom,punts) 
    try:
        basepath = os.path.dirname(__file__)
        ruta = os.path.join(basepath, "data", "ranking.csv")
        if os.path.exists(ruta):
            exists = True
        else:
            exists = False
        with open(ruta, "a", encoding="utf-8") as ranking:
            if exists == False:
                exists = True
                ranking.write("nom,punts\n")
            ranking.write(f"{nom},{round(puntuacio, 2)}\n")

    except ValueError:
       print("Ha ocurregut un error...")

def LlegirRanking():
    basepath = os.path.dirname(__file__)
    ruta = os.path.join(basepath, "data", "ranking.csv")
    try:
        with open(ruta, "r", encoding="utf-8") as ranking:
            ranks = []
            csv = False          
            if ruta.endswith(".csv"):
                csv = True
            for linia in ranking:
                if csv == True:
                    csv = False
                    continue
                saltar = SaltarLinia(linia.strip(), 2)
                if saltar == True:
                    continue
                ranks.append(linia.strip().split(","))
        return ranks
    except ValueError:
        print("El fitxer ranking.txt no esta...")

def SaltarLinia(linia, camps = 2):
    saltar = False
    if not linia:
        saltar = True
    if len(linia.strip().split(",")) > camps:
        saltar = True
    return saltar 

def MostrarRankingOrdenat(ranks):
    ranking = map(lambda x: (x[0], float(x[1])), ranks)
    ranking = sorted(ranking, key=lambda x: x[1], reverse=True)
    for i in ranking:
        print(f"{i[0]}, {i[1]}")

def main():
    print("!! - Joc de Preguntes - !!")

if __name__ == "__main__":
    main()