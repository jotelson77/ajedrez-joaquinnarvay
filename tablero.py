from piezas import Peon, Torre, Caballo, Alfil, Reina, Rey

class Tablero:
    def __init__(self):
        self.piezas = []
        self.inicializar()

    def inicializar(self):
        # Peones
        for c in "abcdefgh":
            self.piezas.append(Peon("blanco", f"{c}2"))
            self.piezas.append(Peon("negro", f"{c}7"))

        # Torres
        self.piezas.append(Torre("blanco", "a1"))
        self.piezas.append(Torre("blanco", "h1"))
        self.piezas.append(Torre("negro", "a8"))
        self.piezas.append(Torre("negro", "h8"))

        # Caballos
        self.piezas.append(Caballo("blanco", "b1"))
        self.piezas.append(Caballo("blanco", "g1"))
        self.piezas.append(Caballo("negro", "b8"))
        self.piezas.append(Caballo("negro", "g8"))

        # Alfiles
        self.piezas.append(Alfil("blanco", "c1"))
        self.piezas.append(Alfil("blanco", "f1"))
        self.piezas.append(Alfil("negro", "c8"))
        self.piezas.append(Alfil("negro", "f8"))

        # Reyes y reinas
        self.piezas.append(Reina("blanco", "d1"))
        self.piezas.append(Rey("blanco", "e1"))
        self.piezas.append(Reina("negro", "d8"))
        self.piezas.append(Rey("negro", "e8"))

    def pieza_en(self, pos):
        for pieza in self.piezas:
            if pieza.posicion == pos:
                return pieza
        return None
