from .board import abc

class Player:
    def __init__(self, name: str, player_number: int):
        self.name = name
        self.player_number = player_number

    def choose_move(self, board): #Methode soll in Basisklasse stehen aber für eigneen Klasse definiert werden
        raise NotImplementedError

class HumanPlayer(Player):
    def __init__(self, name, player_number):
        super().__init__(name, player_number)

    def choose_move (self, board):
        
        while True:
            try:
                zug = input("Wähle deinen Zug: ")
                row_raw = int(zug[:-1]) #wählt alles außer letztes zeichen aus, damit auch zweistellige Ziffern erkannt werden 
                column_raw = zug[-1].lower() #.lower(), damit auch großgeschriebene Züge erkannt werden
                
                column = abc.index(column_raw) #Umwandlung in index fürs array
                row = row_raw - 1
            
            except (ValueError, IndexError): #Value: "abc" kann nicht als zahl umgewandelt werden , Index: bei leerer Eingabe bspw.
                print ("Bitte gültigen Zug eingeben. Beispiel: 3b")
                continue

            if row not in range(board.m) or column not in range(board.n):
                print ("Zug nicht möglich! Außerhalb des Boards.")
                continue

            if board.array[row, column] == 0: #Prüfung, ob Feld frei ist 
                return (row, column)
            else: 
                print ("Feld bereits belegt.")



