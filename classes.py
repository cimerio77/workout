

class Cedido:
   def __init__(self, mat, nome, cpf, cnpj, processo, esfera):
       self.mat = mat
       self.nome = nome
       self.cpf = cpf
       self.cnpj = cnpj
       self.processo = processo
       self.esfera = esfera


Cedido1 = Cedido(1068406, "emilio angelo beneti", "", "29138302000102", "08657009474202147", "mun")
Cedido2 = Cedido(1069677, "joao almeida de carvalho junior", "", "08806721000103", "", "mun")

#print(Cedido2.nome)


class Empenho:
    def __init__(self, numero, nome, nd, fonte, ptres):
        self.numero = numero
        self.nome = nome
        self.nd = nd
        self.fonte = fonte
        self.ptres = ptres

Empenho1 = Empenho(1, "ajuda de custo", "339093", "0174000000", "89661")
Empenho2 = Empenho(2, "pss patronal", "319113", "0100000000", "128481")


print(Empenho2.nome)