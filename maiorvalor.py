def maiorvalor(lista):
    if not lista:
        return None  # Retorna None se a lista estiver vazia
    maior = lista[0]  # Assume o primeiro elemento como o maior inicialmente
    for numero in lista:
        if numero > maior:
            maior = numero  # Atualiza o maior valor encontrado
    return maior