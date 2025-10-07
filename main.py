from tablero import Tablero
from movimientos import mover_pieza
from utilidades import dibujar

if __name__ == "__main__":
    tablero = Tablero()
    
    turno_blanco = True
    while True:
        dibujar(tablero)
        if turno_blanco:
            mov = input("Tu movimiento (ej: e2 e4 o 'salir'): ").lower()
            if mov == "salir":
                break
            try:
                origen, destino = mov.split()
                mover_pieza(tablero, origen, destino)
            except:
                print(" Movimiento no registrado. Usa formato: origen destino (ej: a2 a4)")
        turno_blanco = not turno_blanco
