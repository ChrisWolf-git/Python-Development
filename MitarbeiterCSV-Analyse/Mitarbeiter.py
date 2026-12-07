from pathlib import Path
import csv

class Mitarbeiter:

    def __init__(self, name, abteilung, gehalt):
        self.name = name
        self.abteilung = abteilung
        self.gehalt = gehalt

def CSVMitarbeiterEinlesen(CSV):
    CSV_pfad = Path(__file__).with_name(CSV)

    with CSV_pfad.open("r", encoding="utf-8", newline="") as datei:
         return [
            Mitarbeiter(
                zeile["name"],
                zeile["abteilung"],
                int(zeile["gehalt"])
            )
            for zeile in csv.DictReader(datei)
        ]


def mitarbeiter_auswertung():
    mitarbeiter_liste = CSVMitarbeiterEinlesen("test.csv")
    sum_salary = 0
    highest_salary = 0
    IT_Coworker = []
    for mitarbeiter in mitarbeiter_liste:
        sum_salary += mitarbeiter.gehalt
        if highest_salary < mitarbeiter.gehalt:
            highest_salary = mitarbeiter.gehalt
        if mitarbeiter.abteilung == "IT":
            IT_Coworker.append(mitarbeiter.name)
    average_salary = sum_salary / len(mitarbeiter_liste)
    print(f'''
Der Durchschnittliche Gehalt ist {average_salary}
Das höchste Gehalt ist {highest_salary}'''.strip())
    for Coworker in IT_Coworker:
        print(Coworker, "ist mitarbeiter der IT")
mitarbeiter_auswertung()