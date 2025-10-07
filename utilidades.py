def dibujar(tablero):
    print("\n   a b c d e f g h")
    print("  -----------------")
    for fila in range(8, 0, -1):
        linea = str(fila) + " |"
        for col in "abcdefgh":
            pos = f"{col}{fila}"
            pieza = tablero.pieza_en(pos)
            linea += (pieza.simbolo() if pieza else ".") + " "
        print(linea + "|" + str(fila))
    print("  -----------------")
    print("   a b c d e f g h\n")
