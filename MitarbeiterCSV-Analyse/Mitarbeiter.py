from pathlib import Path
import csv

# Mitarbeiter Class
class Mitarbeiter:

    # Initialsierung Mitarbeiter definiert
    def __init__(self, name, abteilung, gehalt):
        self.name = name
        self.abteilung = abteilung
        self.gehalt = gehalt

# CSV Mitarbeiter Daten einlesen
def CSVMitarbeiterEinlesen(CSV):
    CSV_pfad = Path(__file__).with_name(CSV)

# Mitarbeiter in einer Liste zurückgeben
    with CSV_pfad.open("r", encoding="utf-8", newline="") as datei:
         return [
            Mitarbeiter(
                zeile["name"],
                zeile["abteilung"],
                int(zeile["gehalt"])
            )
            for zeile in csv.DictReader(datei)
        ]

# Auswertung der Mitarbeiter Daten
def mitarbeiter_auswertung():
    mitarbeiter_liste = CSVMitarbeiterEinlesen("test.csv")
    sum_salary = 0
    highest_salary = 0
    IT_Coworker = []
    # Ermittlung der Daten
    for mitarbeiter in mitarbeiter_liste:
        sum_salary += mitarbeiter.gehalt
        if highest_salary < mitarbeiter.gehalt:
            highest_salary = mitarbeiter.gehalt
        if mitarbeiter.abteilung == "IT":
            IT_Coworker.append(mitarbeiter.name)
    average_salary = sum_salary / len(mitarbeiter_liste)
    # Ausgabe Durchschnittgehalt, Höchstes Gehalt und alle Mitarbeiter der IT
    print(f'''
Der Durchschnittliche Gehalt ist {average_salary}
Das höchste Gehalt ist {highest_salary}'''.strip())
    for Coworker in IT_Coworker:
        print(Coworker, "ist mitarbeiter der IT")


mitarbeiter_auswertung()