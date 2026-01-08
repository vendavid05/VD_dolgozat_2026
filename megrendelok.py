from Megrendelo import megrendelo

megrendelo_lista=[]

def fajlbeolvasas():
   
    f = open("megrendelok.txt", "r",encoding="UTF-8")
    f.readline()
    megrendelo_lista=f.readlines()
    print(megrendelo_lista)
    print(type(megrendelo_lista))
    f.close()


def renedes(): 
    i=0
    while i < len(megrendelo_lista):
        sor=megrendelo_lista[i].strip().split("$")
        rendeles=megrendelo(sor[0],sor[1],int(sor[2]),sor[3],sor[4])
        megrendelo_lista.append(rendeles)
        i+=1
    print(megrendelo_lista)
    print("rendelesek szama:",i)
renedes()
fajlbeolvasas()