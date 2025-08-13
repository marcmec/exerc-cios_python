numeros = [987654321,2,7654321,56,1234567, 1, 88888,3,42,999999,5,1000000000,13,101010,7,444, 9, 2, 13, 9]

entrada = int(input("qual numero voce quer encontrar?"))

def encontra_numero(lista,entrada):

    for numero in lista:
        if entrada == numero:
            print("você encontrou o número")
            break
        else:
            print("não encontrou")



encontra_numero(numeros,entrada)
