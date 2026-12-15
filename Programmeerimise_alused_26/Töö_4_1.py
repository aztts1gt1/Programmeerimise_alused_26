import random

# 1. Kordustega nimed 🔁
# Antud on loend, kus nimed korduvad. Koosta programm, mis väljastab nimed ilma kordusteta.

# Eemaldame loendist korduvad nimed
nimed = ["Mari", "Jaan", "Mari", "Anna", "Jaan", "Karl"]
uued_nimed = []
for nimi in nimed:
    if nimi not in uued_nimed:
        uued_nimed.append(nimi)
print("Nimed ilma kordusteta:", uued_nimed)
print()



# 3. Tärnide lintdiagramm ⭐
# Kasuta loendis olevaid arve ja joonista tärnidest diagramm. Näiteks loendi [18, 19, 32, 41, 52, 12] korral:
# ******************
# *******************
# ********************************
# *****************************************
# ****************************************************
# ************

# Prindime iga arvu kohta vastava arvu tärne
arvud = [18, 19, 32, 41, 52, 12]
for arv in arvud:
    print("*" * arv)
print()



# 4. „Arvud“ 🤷‍♂️
# Leia loendi suurim arv, jaga see loendi pikkusega ja pane tulemus suurima arvu asemele.

# Leiame loendi suurima arvu, jagame selle pikkusega ja asendame loendis
arvud = [5, 10, 25, 15, 20]
suurim = max(arvud)
koht = arvud.index(suurim)
arvud[koht] = suurim / len(arvud)
print("Muudetud loend:", arvud)
print()



# 8. Nimed 👥
#     Küsi kasutajalt viis nime.
#     Salvesta nimed loendisse ja kuva need tähestiku järjekorras.
#     Kuva viimasena lisatud nimi.
#     Lisa võimalus nimekirjas olevaid nimesid muuta ✍️

# Küsime 5 nime ja sorteerime tähestiku järjekorras
nimed = []
for i in range(5):
    nimi = input("Sisesta nimi => ")
    nimed.append(nimi)

viimane = nimed[-1]
nimed.sort()
print("Nimed tähestiku järjekorras:", nimed)
print("Viimasena lisatud nimi:", viimane)

# Menüü nimede lisamiseks, muutmiseks ja kuvamiseks
while True:
    print("\nVali tegevus:")
    print("1 - Lisa nimi")
    print("2 - Muuda nime")
    print("3 - Kuva loend")
    print("0 - Välju")
    valik = input("Sinu valik => ")

    if valik == "1":
        uus = input("Sisesta uus nimi => ")
        nimed.append(uus)
        nimed.sort()
    elif valik == "2":
        vana = input("Millist nime tahad muuta? => ")
        if vana in nimed:
            uus_nimi = input("Sisesta uus nimi => ")
            koht = nimed.index(vana)
            nimed[koht] = uus_nimi
            nimed.sort()
        else:
            print("Seda nime ei ole loendis")
    elif valik == "3":
        print("Praegune loend:", nimed)
    elif valik == "0":
        print("Menüü suletud.")
        break
    else:
        print("Vale valik, proovi uuesti!")
print()



# 11. Sorteerimine 📊
# Sorteeri arvude loend absoluutväärtuse järgi:
#     kasvavalt ⬆️
#     või kahanevalt ⬇️

# Sorteerime loendi absoluutväärtuse järgi
arvud = [-5, 2, -10, 7, -1, 3]
print("Algne loend:", arvud)
print("1 - kasvavalt")
print("2 - kahanevalt")
valik = input("Sisesta valik => ")

if valik == "1":
    arvud.sort(key=abs)
    print("Kasvavalt:", arvud)
elif valik == "2":
    arvud.sort(key=abs, reverse=True)
    print("Kahanevalt:", arvud)
else:
    print("Vale valik")
print()
