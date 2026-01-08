import random
lista = []
def sorozat():
    lista = []
    while len(lista)<5:
        szam = random.randint(1,10)
        lista.append(szam)
    print(lista[0],"!",lista[1],"!",lista[2],"!",lista[3],"!",lista[4],"!")

    return lista

def nagyobb():
    db = 0 
    i = 1 
    while i < 5:
        if lista[i] > lista[i-1]:
            db += 1
        i+=1
    print(db) 
