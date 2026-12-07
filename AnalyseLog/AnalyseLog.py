import json
from pathlib import Path

def readLog(log_datei):
    log_pfad = Path(__file__).with_name(log_datei)
    with log_pfad.open("r", encoding="utf-8") as datei:
        return json.load(datei)

def analyse_Log(log_datei):
    meldungen = readLog(log_datei)
    auswertung = {"WARNING": 0, "ERROR": 0, "INFO": 0}

    for meldung in meldungen:
        meldung = meldung.upper()
        for typ in auswertung:
            if typ in meldung:
                auswertung[typ] += 1

    print(auswertung)

analyse_Log("log")