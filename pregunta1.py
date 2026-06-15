import copy

laberinto_original = [
    ['F',  1,  1,  1,  0,  1,  1,  1,  1],
    [-2,   0,  0, -1,  0,  1,  0,  1,  0],
    [ 1,   1,  0,  1,  1,  1,  0,  1,  0],
    [ 0,   1,  0, -1,  0,  0,  0, -1,  0],
    [ 1,   1,  1,  1,  1,  1,  1,  1,  0],
    [-1,   0,  0,  0,  0,  0,  0,  1,  1],
    [ 1,   1,  1,  1, -1,  1,  1,  1,  0],
    [ 1,   0,  0,  1,  0,  1,  0,  1,  0],
    ['I',  1, -1,  1,  1,  1,  0,  1,  1]
]

direcciones = [
    (1, 0),   
    (0, 1),   
    (-1, 0),  
    (0, -1)   
]

def obtener_valor(celda):
    if celda == 'I' or celda == 'F':
        return 1
    return int(celda)

def es_valido(r, c, visitados):
    if r < 0 or r >= 9 or c < 0 or c >= 9:
        return False
    if laberinto_original[r][c] == 0 or laberinto_original[r][c] == '0':
        return False
    if (r, c) in visitados:
        return False
    return True

def resolver_laberinto(r, c, vidas, visitados, camino):
    visitados.add((r, c))
    camino.append((r, c, vidas))

    if r == 0 and c == 0:
        return True

    for dr, dc in direcciones:
        nr, nc = r + dr, c + dc
        
        if es_valido(nr, nc, visitados):
            valor_celda = obtener_valor(laberinto_original[nr][nc])
            nuevas_vidas = vidas
            
            if valor_celda == -1:
                nuevas_vidas -= 1
            elif valor_celda == -2:
                nuevas_vidas -= 2
                
            if nuevas_vidas > 0:
                if resolver_laberinto(nr, nc, nuevas_vidas, visitados, camino):
                    return True

    visitados.remove((r, c))
    camino.pop()
    return False

def imprimir_matriz(matriz):
    for fila in matriz:
        print(" \t".join(str(x).rjust(2) for x in fila))
    print()

def main():

    print("      LABERINTO ORIGINAL")
    imprimir_matriz(laberinto_original)

    visitados = set()
    camino = [] 
    vidas_iniciales = 3
    fila_inicio, col_inicio = 8, 0 

    exito = resolver_laberinto(fila_inicio, col_inicio, vidas_iniciales, visitados, camino)

    print("      RESULTADO DEL ALGORITMO")
    
    if exito:
        print("¡ÉXITO! El ratón ha encontrado una ruta viable para salir.\n")
        print("--- AVANCE PASO A PASO ---")
        
        matriz_solucion = copy.deepcopy(laberinto_original)
        
        for paso, (r, c, v) in enumerate(camino):
        
            print(f"Paso {paso+1:02d} -> Coordenada: ({r},{c}) | Vidas restantes: {v}")
            
   
            if matriz_solucion[r][c] not in ['I', 'F']:
                matriz_solucion[r][c] = '*' 
                
        print("   MATRIZ DE SOLUCIÓN (Camino = *)")
        imprimir_matriz(matriz_solucion)
    else:
        print("FRACASO. Todos los caminos viables le hacen perder al ratón sus 3 vidas.")

if __name__ == "__main__":
    main()