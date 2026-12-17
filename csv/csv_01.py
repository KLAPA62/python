# csv file megnyitása és excelbe olvasása

import csv

fajlnev = "ugyfelek.csv"

# 1. Minta CSV fájl létrehozása (pontosvesszővel elválasztva, magyar Excel-kompatibilis módon)
adatok = [
    ["Nev", "Email", "Varos", "Ertek_HUF"],
    ["Kiss Anna", "anna@pelda.hu", "Budapest", 120000],
    ["Nagy Peter", "peter@pelda.hu", "Kapolnasnyek", 85000],
    ["Szabo Eva", "eva@pelda.hu", "Gyor", 210000],
]

with open(fajlnev, mode="w", newline="", encoding="utf-8-sig") as f:
    iro = csv.writer(f, delimiter=";")
    iro.writerows(adatok)

# 2. CSV fájl megnyitása és soronkénti beolvasása szótárként (DictReader)
with open(fajlnev, mode="r", newline="", encoding="utf-8-sig") as f:
    olvaso = csv.DictReader(f, delimiter=";")
    for sor in olvaso:
        print(f"{sor['Nev']} ({sor['Varos']}) - {sor['Ertek_HUF']} Ft")

# employees_from_dict.csv  // C:\Users\T360-v3-OPDA-s06\Downloads\files\employees_from_dict.csv
