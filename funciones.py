import numpy as np
from scipy.linalg import *

def calcularLU(A):

    n = A.shape[0] # Obtener el tamaño de la matriz cuadrada
    U = A.astype(np.double).copy() # Inicializar U como una copia de la matriz A
    L = np.eye(n, dtype=np.double) # Inicializar L como una matriz identidad

    for i in range(n): 
        factor = U[i+1:, i] / U[i, i] # Calcular el factor de escalamiento (a_ij <-- a_ij-(a_ik/a_kk)*a_kk, con 1<=k<=n, k<i<=n)
        L[i+1:, i] = factor # Guardar el factor en la columna i de L (debajo de la diagonal)
        factor = np.array(factor).reshape(-1, 1) # convierte el vector (tupla) factor en una matriz 2x1
        U[i+1:] -= factor[:]*U[i] # Actualizar las filas restantes de U

    return L, U

def inversaLU(A):
    I = np.eye(A.shape[0])
    L, U = calcularLU(A)

    # Resolver LY = I (hacia adelante)
    Y = solve_triangular(L, I, lower=True)

    # Resolver UX = Y (hacia atrás)
    inversa_A = solve_triangular(U, Y, lower=False)
 
    return inversa_A

def permutacionP(A):
    n = len(A)
    # Inicializar P como la matriz identidad
    P = np.eye(n)
    # Convertir A en una matriz flotante para evitar errores de redondeo
    A = A.astype(float)
    
    # Recorrer columnas para aplicar el pivoteo parcial
    for i in range(n):
        # Buscar el pivote (elemento máximo en la columna i a partir de la fila i)
        max_row = np.argmax(abs(A[i:, i])) + i
        
        # Si el pivote no está en la fila actual, intercambiar filas
        if i != max_row:
            # Intercambiar filas en A
            A[[i, max_row]] = A[[max_row, i]]
            # Intercambiar filas en P
            P[[i, max_row]] = P[[max_row, i]]
        
        # Realizar la eliminación gaussiana en las filas siguientes
        for j in range(i+1, n):
            factor = A[j, i] / A[i, i]
            A[j, i:] -= factor * A[i, i:]
    
    return P