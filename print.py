#print ('5 + 5 * 2)
#print ('gostou do programa?')

#precisa colocar os dois separados por espaco. nao use enter
choice = input('entre o nome e a matricula: ')

dados = choice.split()
x = dados[0]
y = dados[1]

print(x,y)