
# TUNNITÖÖ:



from Minu_Oma_Moodul import *
import math

# Funktsioon tervita()
kasutaja = input("Siseta oma nimi: ")
tervita(kasutaja)
tervita("Kati")

# Funktsioon korruta()
print(korruta(5, 10))
korrutis = korruta (3, 4)
print(korrutis)
arv1 = float(input("Siseta esimene arv: "))
arv2 = float(input("Siseta teine arv: "))
print(korruta(arv1, arv2))

# Funktsioon nelinurk()
l = float(input("Laius: "))
k = float(input("Kõrgus: "))
S, P = nelinurk(l, k)
print(f"Nelinurga pindala on: {S}")
print(f"Nelinurga perimeetr on: {P}")

# Funktsioon tervita_keelena()
nimi = input("Siseta oma nimi: ")
tervita_keelena(nimi)
keel = input("Sisesta oma eelistatud keel (et/en/ru): ")
tervita_keelena(nimi, keel)

# Funktsioon arvuta_käibemaks()
while True:
    try:
        hind = float(input("Sisesta toote hind ilma käibemaksuta: "))
        if hind < 0:
            print("Hind ei saa olla negatiivne. Proovi uuesti.")
            continue
        break
    except ValueError:
        print("Palun sisesta kehtiv arv.")
käibemaks = arvuta_käibemaks(hind)
print(f"Toote käibemaks on: {käibemaks}")

# Rekursiivsed funktsioonid faktoriaal() ja loenda()
N = faktoriaal(6)
print(N)

print(loenda(10))



# TÖÖ_5_1:



# 1. Lihtsad aritmeetilised tehted
# Kirjuta funktsioon arithmetic, mis võtab 3 argumenti: kaks arvu ja tehte märgi. Kui märk on +, liida arvud; kui -, lahuta; kui *, korruta; kui /, jaga esimene arv teisega. Muul juhul tagasta sõne "Tundmatu tehe".
# Näide:
# arithmetic(6, 3, "/")   →  2.0
# arithmetic(6, 3, "%")   →  Tundmatu tehe

# Funktsioon arvutab kahe arvu tehte vastavalt märgile (+, -, *, /)
def aritmeetika(arv1, arv2, tehe):
    if tehe == "+":
        vastus = arv1 + arv2
    elif tehe == "-":
        vastus = arv1 - arv2
    elif tehe == "*":
        vastus = arv1 * arv2
    elif tehe == "/":
        vastus = arv1 / arv2
    else:
        vastus = "Tundmatu tehe"
    return vastus

print("Ülesanne 1:")
print(aritmeetika(6, 3, "/"))
print(aritmeetika(6, 3, "%"))



# 2. Ruut
# Kirjuta funktsioon square, mis võtab ühe argumendi – ruudu külje pikkuse. Funktsioon tagastab kolm väärtust: ruudu ümbermõõdu, pindala ja diagonaali.
# Näide:
# square(4)   →  (16, 16, 5.66)

# Funktsioon leiab ruudu ümbermõõdu, pindala ja diagonaali
def ruut(külg):
    ümbermõõt = 4 * külg
    pindala = külg * külg
    diagonaal = round(külg * math.sqrt(2), 2)
    return ümbermõõt, pindala, diagonaal

print("\nÜlesanne 2:")
print(ruut(4))
print(ruut(7))



# 3. Aastaajad
# Kirjuta funktsioon season, mis võtab ühe argumendi – kuu numbri (1 kuni 12). Funktsioon tagastab aastaaja: talv, kevad, suvi või sügis.
# Näide:
# season(4)   →  kevad

# Funktsioon tagastab kuu numbri järgi aastaaja
def aastaaeg(kuu):
    if kuu == 12 or kuu == 1 or kuu == 2:
        tulemus = "talv"
    elif kuu >= 3 and kuu <= 5:
        tulemus = "kevad"
    elif kuu >= 6 and kuu <= 8:
        tulemus = "suvi"
    elif kuu >= 9 and kuu <= 11:
        tulemus = "sügis"
    else:
        tulemus = "Vale kuu"
    return tulemus

print("\nÜlesanne 3:")
print(aastaaeg(4))
print(aastaaeg(11))



# 10. Liigaasta
# Kirjuta funktsioon is_year_leap, mis võtab ühe argumendi – aasta. Funktsioon tagastab True, kui aasta on liigaasta, ja False muul juhul.
# Näide:
# is_year_leap(2024)   →  True
# is_year_leap(1900)   →  False

# Funktsioon kontrollib, kas antud aasta on liigaasta
def kas_on_liigaasta(aasta):
    if (aasta % 4 == 0 and aasta % 100 != 0) or (aasta % 400 == 0):
        tulemus = True
    else:
        tulemus = False
    return tulemus

print("\nÜlesanne 10:")
print(kas_on_liigaasta(2024))
print(kas_on_liigaasta(1900))



# 11. Pangahoius
# Kasutaja paneb panka a eurot years aastaks. Aastaintress on 10%: igal aastal kasvab summa 10%, ka eelmiste aastate intressilt. Kirjuta funktsioon bank, mis võtab argumendid a ja years ja tagastab lõppsumma.
# Näide:
# bank(1000, 3)   →  1331.0

# Funktsioon arvutab pangahoiuse lõppsumma 10% aastaintressiga
def pangahoius(summa, aastad):
    kogusumma = summa
    for aasta in range(aastad):
        kogusumma = kogusumma * 1.10
    return round(kogusumma, 2)

print("\nÜlesanne 11:")
print(pangahoius(1000, 3))
print(pangahoius(500, 5))





