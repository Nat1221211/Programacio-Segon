# Arxiu: joc.py
# Autor: Bernat Puig Casals
# Data: 2 de Febrer de 2026
# Descripcio:
# Creem el modul d'utilitats del joc de preguntes.
import os

def ClearScreen():
    os.system("cls" if os.name == "nt" else "clear")

def main():
    print("!! - Joc de Preguntes - !!")

if __name__ == "__main__":
    main()