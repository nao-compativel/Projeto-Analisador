# Algoritmo de complexidade O(n)
def encontrar_maior_elemento(lista):
    maior = lista[0]
    for elemento in lista: # Um laço simples
        if elemento > maior:
            maior = elemento
    return maior