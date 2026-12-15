
print("Vali programm:")    # lisasin menüü
print("1 - Suurim arv")
print("2 - Valuutavahetus")
print("3 - Jõusaali kuutasu")
valik = input("Sisesta valik (1-3) => ")

if valik == "1":
    print("Suurim arv")    # olid erinevad jutumärgid panin samad
    while True:
        try:
            a = float(input("Sisesta 1. arv => "))    # a oli tekstina aga peab olema arv panin float
            b = float(input("Sisesta 2. arv => "))    # üks ) oli puudu panin )
            c = float(input("Sisesta 3. arv => "))
            break
        except ValueError:
            print("See ei ole arv")

    if a >= b and a >= c:    # oli or aga peab olema and ja : oli puudu
        print("Suurim on", a)
    elif b >= a and b >= c:
        print("Suurim on", b)
    else:
        print("Suurim on", c)    # ei olnud taanet panin taande

    # lisasin ka vähima arvu leidmise
    if a <= b and a <= c:
        print("Vähim on", a)
    elif b <= a and b <= c:
        print("Vähim on", b)
    else:
        print("Vähim on", c)

elif valik == "2":
    print("Valuutavahetus")
    while True:
        try:
            summa = float(input("Sisesta summa eurodes => "))
            if summa <= 0:    # summa ei tohi olla 0 ega negatiivne
                print("Summa peab olema suurem kui 0")
            else:
                break
        except ValueError:
            print("See ei ole arv")

    valuuta = input("Sisesta valuuta (USD/GBP) => ")
    if valuuta == "USD" or valuuta == "usd":    # oli and aga valuuta ei saa olla korraga USD ja usd panin or
        print("Saad", round(summa * 1.08, 2), "USD")    # oli + aga peab olema * panin *
    elif valuuta == "GBP" or valuuta == "gbp":    # oli üks = panin kaks == ja lisasin gbp
        print("Saad", round(summa * 0.85, 2), "GBP")
    else:
        print("Tundmatu valuuta")

elif valik == "3":
    print("Jõusaali kuutasu")
    while True:
        try:
            vanus = int(input("Sisesta vanus => "))
            break
        except ValueError:
            print("See ei ole täisarv")

    tudeng = input("Kas oled tudeng (jah/ei)? => ")
    if vanus <= 15:    # oli =< aga peab olema <= panin <=
        print("Alla 16-aastased jõusaali ei pääse")
    elif tudeng == "jah":    # oli else if aga peab olema elif
        print("Kuutasu: 25 €")
    elif vanus >= 65:
        print("Kuutasu: 20 €")
    else:    # : oli puudu ja võtsin vanus >= 16 ära sest muidu soodustused ei töötanud
        print("Kuutasu: 40 €")    # ) oli puudu panin )

else:
    print("Vigane valik.")
