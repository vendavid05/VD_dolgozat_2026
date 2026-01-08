def regisztracio():
    nev = input("Add meg a teljes neved: ")
    email = input("Add meg az email címed: ")
    jelszo = input("Add meg a jelszavad: ")
    if len(jelszo)>6:
        print("Sikeres regisztráció",nev,email)
    if len(jelszo)==0:
        print("Sikertelen regisztráció(üres jelszó:)")
    else:
        print("Sikertelen regisztráció(kevés karakter)")
    if len(jelszo)>6:
        print("Név:",nev)
        print("Email cim:",email)
        print("jelszó:",jelszo)
regisztracio()