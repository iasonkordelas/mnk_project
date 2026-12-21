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
        self.array = np.zeros((self.n,self.m),int) #hiermit arbeiten, wenn Stein gesetzt wird oder für die Prüfung oder so plz


    def display(self): #zeigt das aktuelle Board mit ".", X, O an
        df=pd.DataFrame(self.array,columns=abc[:self.m],index=range(1,self.n+1))  #Damit man mit array weiter arbeiten kann und pd.Dataframe für visuell
        print(df.replace(0, ".").replace(1, "X").replace(2, "O"))

    
    def winner(self):
        def check(row, col, dia_r, dia_l): #Reihe, Spalte, Diagonal Rechts, Diagonal Links
            player = self.array[row, col]
            if player == 0:
                return False
            counter = 1
            while counter < self.k:
                if (0 <= row + dia_r * counter < self.m
                        and 0 <= col + dia_l * counter < self.n
                        and self.array[row + dia_r * counter, col + dia_l * counter] == player):
                    counter += 1
                else:
                    return False
            return True

        richtungen = [(0, 1), (1, 0), (1, 1), (1, -1)]  # rechts, unten, diag. rechts, diag. links

        for row in range(self.m):
            for col in range(self.n):
                for dia_r, dia_l in richtungen:
                    if check(row, col, dia_r, dia_l):
                        return int(self.array[row, col])
        return None

#Winnerfunktion passt, bloß muss das Spiel/die Spielschleife gebreaked werden und damit dann player1/2/random/smartplayer is Winner angezeigt werden.
#"If winner() ==True: break, print(f"{playerx} won"), else: pass"sollte in die Game funktion reingeschrieben werden irgendwie

  
    def place (self, tupel, player_number):
        row, col = tupel
        self.array[row, col] = player_number



#Generierung der einzelnen Levels, siehe Punkt 2 bei der Vorgabe
level_1 = Board(5,5,4) 
level_2 = Board(8,8,4)
level_3 = Board(10,10,5)

