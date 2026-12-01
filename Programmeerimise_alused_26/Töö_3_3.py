
print("*** Arvu uurimine ***")
print()
while True:   # ei oli :    kirjutanud :
    try:
        arv = abs(int(input("Sisesta täisarv => ")))    # ei olnud kolmase )    panin )
        break
    except ValueError:
        print("See ei ole täisarv")
if arv == 0:    # oli "0" tekstina aga peab olema 0 number    võtsin jutumärgid ära
    print("Nulliga pole mõtet midagi teha")
else:
    b = arv
    summa = 0
    suurim = 0      # oli kaks == aga peab olema =
    while b > 0:
        number = b % 10     # oli / ja andis koma arvu aga peab olema %    panin %
        summa += number     # oli =+ ja ei liitnud aga peab olema +=    panin +=
        if number > suurim:     # oli < ja otsis väiksemat aga peab olema >    panin >
            suurim = number
        b = b // 10
    print("Numbrite summa:", summa)      # peab olema enne summa koma ei olnud                panin komat
    print("Suurim number:", suurim)
    print()

    b = arv     # b sai eelmises tsüklis 0 ja uus tsükkel ei töötanud    panin b = arv tagasi
    tagurpidi = 0
    while b > 0:
        tagurpidi = tagurpidi * 10 + b % 10
        b = b // 10
    print("Tagurpidi arv:", tagurpidi)
    if tagurpidi == arv:    # peab olema == aga oli =     panin kaks = 
        print("Arv on palindroom")    # oli erinevad "' peavad olema samad     panin kaks ""
    else:       # pärast else peab olema : aga ei olnud 
        print("Arv ei ole palindroom")

