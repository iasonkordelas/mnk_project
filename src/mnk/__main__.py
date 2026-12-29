from .game import Game
from .player import HumanPlayer #,RandomPlayer, SmartPlayer

def main():
    while True:
        start = input("\n"
        "Willkommen bei MNK! \n \n" \
        "Bitte wähle zuerst einen Spielmodus: \n" \
        "1 - Mensch gegen Mensch \n" \
        "2 - Mensch gegen KI \n" \
        "3 - KI gegen KI \n"
    )
        if start == "1":
            name1 = input("Name für Spieler 1: ")
            name2 = input("Name für Spieler 2: ")

            player1 = HumanPlayer(name1, 1)
            player2 = HumanPlayer(name2, 2)
            break

        elif start == "2":
            print("Noch nicht verfügbar")
        elif start == "3":
            print("Noch nicht verfügbar ")
        else:
            print("Ungültige Eingabe!")

    while True:
        level = input(
        "Wähle nun die größe des Spielfeldes: \n" \
        "1 - 5x5, k = 4 \n" \
        "2 - 8x8, k = 4 \n" \
        "3 - 10x10, k = 5 \n" \
        "4 - individuell wählbares Feld \n"
    )
        if level == "1":
            game = Game(5, 5, 4, player1, player2)
            break
        elif level == "2":
            game = Game(8, 8, 4, player1, player2)
            break
        elif level == "3":
            game = Game(10, 10, 5, player1, player2)
            break
        elif level == "4":
            print("Noch nicht verfügbar") #input für m,n,k und dann daraus erstellen lassen
        else:
            print("Ungültige Eingabe!")

    game.start()

if __name__ == "__main__":
    main()