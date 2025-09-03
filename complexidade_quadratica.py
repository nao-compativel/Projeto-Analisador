# Algoritmo de complexidade O(n^2)
# Exemplo: Bubble Sort simples
def ordenar_lista_simples(lista):
    n = len(lista)
    for i in range(n): # Laço externo
        for j in range(0, n-i-1): # Laço interno aninhado
            if lista[j] > lista[j+1]:
                lista[j], lista[j+1] = lista[j+1], lista[j]
    return lista