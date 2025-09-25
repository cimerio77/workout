import sqlite3
from tkinter.constants import INSERT

conn = sqlite3.connect('test_sqlite.db')

c = conn.cursor()

# tabela1 = ('''CREATE TABLE empenho
#              (numero INTEGER PRIMARY KEY, nome TEXT, ano INTEGER, natureza_despesa INTEGER, fonte TEXT, pi TEXT, ptres TEXT)''')
#
# tabela2 = ('''CREATE TABLE cessionario
#             (cessionario_cnpj TEXT, cessionario_nome TEXT)''')
#
# tabela3 = ('''CREATE TABLE cedido
# (matricula INTEGER PRIMARY KEY, nome TEXT, processo TEXT, cpf TEXT, esfera TEXT, cessionario_cnpj TEXT,
# FOREIGN KEY(cessionario_cnpj) REFERENCES cessionario(cessionario_cnpj))''')
#
#
# c.execute(tabela1)
# c.execute(tabela2)
# c.execute(tabela)

# linha1 = ('INSERT INTO cessionario VALUES ("29138302000102", "prefeitura de itaguai")')
# linha2 = ('INSERT INTO cessionario VALUES ("03872056000124", "instituto de seguranca publica")')
# linha3 = ('INSERT INTO cedido VALUES (1068406, "emilio angelo benetti", "08657009474202147", "", "municipal", "29138302000102")')
# linha4 = ('INSERT INTO cedido VALUES (1301678, "wagner jose duarte", "", "", "estadual", "03872056000124")')
# linha5 = ('INSERT INTO empenho VALUES (1, "ajuda de custo", 2025, 339093, "0100000000", "RF999AA1AJC", "172256")')
# linha6 = ('INSERT INTO empenho VALUES (2, "pss patronal", 2025, 319113, "0174000000", "RF9990CP000", "128481")')
#
# c.execute(linha1)
# c.execute(linha2)
# c.execute(linha3)
# c.execute(linha4)
# c.execute(linha5)
# c.execute(linha6)
#
# conn.commit()
# conn.close()

c.execute('SELECT * FROM empenho')
print(c.fetchall())