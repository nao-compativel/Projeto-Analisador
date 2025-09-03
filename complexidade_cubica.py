# Algoritmo de complexidade O(n^3)
# Exemplo: Multiplicação de matrizes simples
def multiplicar_matrizes(A, B):
    n = len(A)
    C = [[0 for _ in range(n)] for _ in range(n)]
    
    for i in range(n): # Laço 1
        for j in range(n): # Laço 2 (aninhado)
            for k in range(n): # Laço 3 (aninhado)
                C[i][j] += A[i][k] * B[k][j]
    return C