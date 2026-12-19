from .board import abc

class Player:
    def __init__(self, name: str, player_number: int):
        self.name = name
        self.player_number = player_number

    def choose_move (self, board):
        
        while True:
            try:
                zug = input("Wähle deinen Zug: ")
                row = int(zug[:-1]) #wählt alles außer letztes zeichen aus, damit auch zweistellige Ziffern erkannt werden 
                column = zug[-1].lower() #.lower(), damit auch großgeschriebene Züge erkannt werden
                
                column_index = abc.index(column) #Umwandlung in index fürs array
                row_index = row - 1
            
            except (ValueError, IndexError): #Value: "abc" kann nicht als zahl umgewandelt werden , Index: bei leerer Eingabe bspw.
                print ("Bitte gültigen Zug eingeben. Beispiel: 3b")
                continue

            if row_index not in range(board.m) or column_index not in range(board.n):
                print ("Zug nicht möglich! Außerhalb des Boards.")
                continue

            if board.array[row_index, column_index] == 0: #Prüfung, ob Feld frei ist 
                return (row_index, column_index)
            else: 
                print ("Feld bereits belegt.")



