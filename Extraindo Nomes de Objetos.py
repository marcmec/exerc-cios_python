lista = [
    {"nome": "bento", "idade": 29},
    {"nome": "ana", "idade": 25},
    {"nome": "carlos", "idade": 32},
    {"nome": "marcos", "idade": 40},
    {"nome": "lucas", "idade": 22},
    {"nome": "juliana", "idade": 27},
    {"nome": "fernanda", "idade": 35},
    {"nome": "paulo", "idade": 30},
    {"nome": "amanda", "idade": 28},
    {"nome": "roberto", "idade": 33}
]

def retorna_nome(lista):

    for nome in lista:
        print(nome["nome"])


retorna_nome(lista)