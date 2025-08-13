numeros = [987654321,2,7654321,56,1234567, 1, 88888,3,42,2, 13, 9,999999,5,1000000000,13,101010,7,444, 9]




def remove_duplicadas(lista):
    lista_sem_duplicatas = []
    for numero in lista:
        print(lista_sem_duplicatas)
        if numero not in lista_sem_duplicatas:
            lista_sem_duplicatas.append(numero)
        else:
            print("duplicou aqui o número: ",numero)
    return lista_sem_duplicatas

remove_duplicadas(numeros)