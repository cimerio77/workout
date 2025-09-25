import threading

# def numeros():
#     for i in range(10):
#         print('numero')
#
#
# t1 = threading.Thread(target=numeros)
#
# t1.start()


# def doubles():
#     for i in range(15):
#         i *= 2
#         print(i)
#     print("fim")

i = 1

def doubles():
    global i
    while i < 20:
        i *= 2
        print(i)
    print("fim")

t1 = threading.Thread(target=doubles)
t1.start()
