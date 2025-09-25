try:
    fexcel = open('python.xlsx')
    print(fexcel.read())
except(UnicodeDecodeError):
    print("o arquivo nao eh compativel")