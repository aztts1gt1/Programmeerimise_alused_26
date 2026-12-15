from Minu_Oma_Moodul import *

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
