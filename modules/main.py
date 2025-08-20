import classes.pessoa
from classes.pessoa import pessoa


p1= pessoa("Marcos", 30)
p2 = pessoa("Ana", 25)
p1.atributos()
p2.atributos()

def namao(nome,idade):
    print("nome:", nome)
    print("idade:", idade)


def emoutrafuncao(nome,idade):
    print("nome:", nome)
    print("idade:", idade)
    return nome, idade  