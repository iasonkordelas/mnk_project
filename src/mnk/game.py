from .board import Board
from .player import Player

class Game :

    def __init__(self, m:int, n:int, k:int, player1:Player, player2:Player):
        self.m = m
        self.n = n
        self.k = k
        self.board = Board(m, n, k)
        self.player1 = player1
        self.player2 = player2

        if player1.player_number != 1 or player2.player_number != 2:
            raise ValueError("Falsche Spielernummer")

    def start(self):
        start = input ("Spiel starten? (j/n): ")

        if start.lower() == "j":
            self.game_loop()

    def game_loop(self):
        current_player = self.player1
        self.board.display()
        
        while self.board.winner() is None:
            print(f"{current_player.name} ist dran!")
            zug = current_player.choose_move(self.board)
            row, col = zug
            self.board.place(row, col, current_player.player_number)
            self.board.display()

            if self.board.winner() is not None:
                print(f"{current_player.name} hat gewonnen!")
                break
            
            if self.board.array[self.board.array == 0].size == 0: #Prüfung,ob es freie Felder (mit 0) gibt
                print("Unentschieden!")
                break

            if current_player == self.player1:
                current_player = self.player2
            else:
                current_player = self.player1
