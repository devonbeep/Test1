import json

# Läs in filen
try:
    with open("kylskåpet_data.json", "r") as f:
        kyl = json.load(f)
except FileNotFoundError:
    kyl = {}

def lagg_till_produkt(namn, dagar, antal, mått):
    if namn in kyl:
        kyl[namn]["antal"] += antal
        if dagar < kyl[namn]["dagar"]:
            kyl[namn]["dagar"] = dagar
    else:
        kyl[namn] = {"dagar": dagar, "antal": antal, "mått": mått}
    spara_till_fil()

def kolla_produkt(namn):
    return kyl.get(namn)

def lista_produkter():
    return kyl

def ta_bort_produkt(namn, antal_att_ta):
    if namn in kyl:
        if kyl[namn]["antal"] > antal_att_ta:
            kyl[namn]["antal"] -= antal_att_ta
        else:
            del kyl[namn]
        spara_till_fil()
        return True
    else:
        return False

def uppdatera_dagar():
    """Minska dagar med 1, skriv ut meddelanden, ta bort utgångna produkter"""
    meddelanden = []
    produkter_att_ta_bort = []
    for namn, info in kyl.items():
        info["dagar"] -= 1
        if info["dagar"] < 0:
            meddelanden.append(f"Din {namn} har gått ut!")
            produkter_att_ta_bort.append(namn)
        elif info["dagar"] <= 7:
            meddelanden.append(f"Din {namn} håller på att gå ut om {info['dagar']} dagar! Använd den snart!")
    # Ta bort utgångna produkter
    for namn in produkter_att_ta_bort:
        del kyl[namn]
    spara_till_fil()
    return meddelanden

def spara_till_fil():
    with open("kylskåpet_data.json", "w") as f:
        json.dump(kyl, f)
