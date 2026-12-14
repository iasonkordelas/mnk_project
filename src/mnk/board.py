import pandas as pd
import numpy as np

#Für Board als Variable zum "beschriften"
abc = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "y", "z"]

class Board:
    def __init__(self, m:int, n:int, k:int):

        '''Generiert ein quadratisches Board, m: Anzahl der Zeilen, n: Anzahl der Spalten, k: Anzahl der aufeinanderfolgenden Zeichen, die zum Sieg erforderlich sind.'''
        if m != n:
            raise ValueError ("Spielfeldgröße: m und n muss gleich groß sein, da das Spielfeld quadratisch sein muss!")
        
        self.m = m
        self.n = n
        self.k = k
        self.array = pd.DataFrame(np.full((n,m),0),columns=abc[:m],index=range(1,n+1)) #hiermit arbeiten, wenn Stein gesetzt wird oder für die Prüfung oder so plz

    def display(self): #zeigt das aktuelle Board mit ".", X, O an
        print(self.array.replace(0, ".").replace(1, "X").replace(2, "O"))

    
    def place (self, row, col, player_number):
            self.array.loc[row, col] = player_number

#Generierung der einzelnen Levels, siehe Punkt 2 bei der Vorgabe
level_1 = Board(5,5,4) 
level_2 = Board(8,8,4)
level_3 = Board(10,10,5)

