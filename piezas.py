class Pieza:
    def __init__(self, color, posicion):
        self.color = color
        self.posicion = posicion

    def mover(self, nuevo_pos):
        self.posicion = nuevo_pos

    def simbolo(self):
        return "?"

class Peon(Pieza):
    def simbolo(self):
        return "♙" if self.color == "blanco" else "♟"

class Torre(Pieza):
    def simbolo(self):
        return "♖" if self.color == "blanco" else "♜"

class Caballo(Pieza):
    def simbolo(self):
        return "♘" if self.color == "blanco" else "♞"

class Alfil(Pieza):
    def simbolo(self):
        return "♗" if self.color == "blanco" else "♝"

class Reina(Pieza):
    def simbolo(self):
        return "♕" if self.color == "blanco" else "♛"

class Rey(Pieza):
    def simbolo(self):
        return "♔" if self.color == "blanco" else "♚"
