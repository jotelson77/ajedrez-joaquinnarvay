
# Clases de piezas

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


# Clase Tablero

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
    

    def mover_pieza(self, origen, destino):
        pieza = self.pieza_en(origen)
        if pieza:
            capturada = self.pieza_en(destino)
            if capturada:
                if capturada.color != pieza.color:
                    self.piezas.remove(capturada)
                    print(f" {capturada.__class__.__name__} {capturada.color} en {destino} fue capturada")
                else:
                    print(" No puedes capturar tu propia pieza.")
                    return
            pieza.mover(destino)
        else:
            print(" No hay pieza en esa posición.")

    def dibujar(self):
        print("\n   a b c d e f g h")
        print("  -----------------")
        for fila in range(8, 0, -1):
            linea = str(fila) + " |"
            for col in "abcdefgh":
                pos = f"{col}{fila}"
                pieza = self.pieza_en(pos)
                linea += (pieza.simbolo() if pieza else ".") + " "
            print(linea + "|" + str(fila))
        print("  -----------------")
        print("   a b c d e f g h\n")

            


# Juego principal

if __name__ == "__main__":
    tablero = Tablero()
    
    turno_blanco = True
    while True:
        tablero.dibujar()
        if turno_blanco:
            mov = input("Tu movimiento (ej: e2 e4 o 'salir'): ").lower()
            if mov == "salir":
                break
            try:
                origen, destino = mov.split()
                tablero.mover_pieza(origen, destino)
            except:
                print(" Movimiento no registrado. Usa formato: origen destino (ej: a2 a4)")
        
