def mover_pieza(tablero, origen, destino):
    pieza = tablero.pieza_en(origen)
    if pieza:
        capturada = tablero.pieza_en(destino)
        if capturada:
            if capturada.color != pieza.color:
                tablero.piezas.remove(capturada)
                print(f" {capturada.__class__.__name__} {capturada.color} en {destino} fue capturada")
            else:
                print(" No puedes capturar tu propia pieza.")
                return
        pieza.mover(destino)
    else:
        print(" No hay pieza en esa posición.")
