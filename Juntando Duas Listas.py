natureza = ["rio", "floresta", "leão", "montanha", "oceano", "estrela", "vento", "cachoeira", "lua", "girassol"]

tecnologia = ["algoritmo", "API", "blockchain", "código", "software", "nuvem", "hardware", "interface", "pixel", "servidor"]

def juntando(lista1,lista2):

    for item in lista2:
        lista1.append(item)
    print(lista1)

juntando(natureza,tecnologia)