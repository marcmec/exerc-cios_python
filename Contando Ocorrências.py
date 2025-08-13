numeros = [987654321,2,7654321,56,1234567, 1, 88888,3,42,999999,5,1000000000,13,101010,7,444, 9, 2, 13, 9]


teste = [1,1,2,1,2,2,3]

entrada = int(input("digite um numero"))
def ocorrencias(lista,entrada):
    soma = 0
    for numero in lista:
        if(entrada == numero):
            soma+=1
    print("o numero",entrada, "ocorreu:",soma," vezes")

ocorrencias(numeros,entrada)
