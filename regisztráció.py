def regisztracio():
    nev = input("Add meg a teljes neved: ")
    email = input("Add meg az email címed: ")
    jelszo = input("Add meg a jelszavad: ")
    while len(jelszo)<6:
        jelszo =input("Sikertelen regisztráció(kevés karakter)")
        if len(jelszo)<=0:
            jelszo = input("Sikertelen regisztráció(üres jelszó)")
    print("Sikeres regisztráció",nev,",",email)
    print("Név:",nev)
    print("Email cim:",email)
    print("jelszó:",jelszo)
regisztracio()

