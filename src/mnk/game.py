from .board import Board
from .player import Player

class Game :

    def __init__(self, m:int, n:int, k:int, player_1:Player, player_2:Player):
        self.m = m
        self.n = n
        self.k = k
        self.board = Board(m, n, k)
        self.player_1 = player_1
        self.player_2 = player_2

        if player_1.player_number != 1 or player_2.player_number != 2:
            raise ValueError("Falsche Spielernummer")

    def start(self):
        start = input ("Spiel starten? (j/n): ")

        if start.lower() == "j":
            self.game_loop()

    def game_loop(self):
        current_player = self.player_1
        
        while self.board.winner() is None:
            self.board.display()
            zug = current_player.choose_move(self.board)
            self.board.place(zug, current_player.player_number)
            self.board.display()

            if self.board.winner() == 1:
                print("Spieler 1 hat gewonnen!")
                break
            if self.board.winner() == 2:
                print("Spieler 2 hat gewonnen!")
                break

            if current_player == self.player_1:
                current_player = self.player_2
            else:
                current_player = self.player_1
