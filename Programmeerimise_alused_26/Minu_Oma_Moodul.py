
def tervita(nimi: str):
    """
    Funktsioon tervitab kasutajat nime järgi.
    nimi: string (str), kasutaja nimi.
    """
    print(f"Tere, {nimi}!")
    
def korruta(a: float, b: float) -> float:
    """
    Funktsioon korrutab kaks arvu.
    a: float, esimene arv
    b: float, teine arv
    """
    return a * b 

def nelinurk(laius: float, kõrgus: float) -> float:
    """
    Funktsioon arvutab nelinurga S ja P.
    laius: float, nelinurga laius
    kõrgus: float, nelinurga kõrgus
    """
    if laius > 0 and kõrgus > 0:
        S = laius * kõrgus
        P = 2 * (laius + kõrgus)
    else:
        S = 0
        P = 0
    return S, P

def tervita_keelena(nimi: str, keel = "et"):
    """
    Funktsioon tervitab kasutajat nime ja keele järgi.
    nimi: str, kasutaja nimi
    keel: str, kasutaja eelistatud keel, vaikmisi "et" (eesti keel)
    """
    if keel == "et" :
        print(f"Tere, {nimi}!")
    if keel == "en" :
        print(f"Hello, {nimi}!")
    if keel == "ru" :
        print(f"Privet, {nimi}!")
    else:
        print(f"Tere, {nimi}! (keel pole toetatud)")

# global muutuja/konstant
# PI = 3.14159
KAIBEMAKS = 0.24
def arvuta_käibemaks(hind: float) -> float:
    """
    Funktsioon arvutab käibemaksu antud hinna põhjal.
    hind: float, toote hond ilma käibemaksa
    """
    return round(hind * KAIBEMAKS, 2)

# Rekrutsiivne funktsioon
# 5! = 5 * 4 * 3 * 2 * 1 = 120
def faktoriaal(n: int) -> int:
    """
    Funktsion arvutab 
    """
    if n == 0:
        return 1
    else:
        return n * faktoriaal(n - 1)

def loenda(n: int):
    """
    Funktsioon loendab n kuni 1.
    n: int,arv kuni milleni loendada
    """
    if n == 0:
        print("Start!")
        return
    print(n)
    loenda(n - 1)



