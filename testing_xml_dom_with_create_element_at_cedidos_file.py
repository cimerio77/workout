import xml.dom.minidom

try:
    domtree = xml.dom.minidom.parse("cedidos.xml")
except Exception as e:
    print(f"Erro ao carregar XML: {e}")
    exit(1)


group = domtree.documentElement

cedidos = [
    {"id" : "1", "nome" : "Assis Fernando da Silva", "matricula" : "1072098"},
    {"id" : "2", "nome" : "Amarilio Luiz", "matricula" : "1513297"}
    
]

for cedido_data in cedidos:
    cedido = domtree.createElement("cedido")
    cedido.setAttribute("id", cedido_data["id"])
    
    nome = domtree.createElement("nome")
    nome.appendChild(domtree.createTextNode(cedido_data["nome"]))
    cedido.appendChild(nome)
   
    matricula = domtree.createElement("matricula") 
    matricula.appendChild(domtree.createTextNode(cedido_data["matricula"]))   
    cedido.appendChild(matricula)

    group.appendChild(cedido)

with open("ajc.xml", "w") as xml_file:
    #domtree.writexml(xml_file)
    domtree.writexml(xml_file, addindent= "\t", newl= "\n")
