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
            except ValueError:
                print ("Bitte gültigen Zug eingeben. Beispiel: 3b")
                continue

            if row not in board.array.index or column not in board.array.columns:
                print ("Zug nicht möglich! Außerhalb des Boards.")
                continue

            if board.array.loc[row, column] == 0: #Prüfung, ob Feld frei ist 
                return (row, column)
            else: 
                print ("Feld bereits belegt.")



