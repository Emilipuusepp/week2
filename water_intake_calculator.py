paevane_norm_ml = 2000
uks_klaas_ml = 250

while True:
    klaaside_arv = input("Sisesta joodud klaaside arv: ")
    if klaaside_arv.isdigit():
        klaaside_arv = int(klaaside_arv)
        break
    else:
        print("Palun sisesta korrektne arv.")

protsent = (klaaside_arv * uks_klaas_ml) / paevane_norm_ml * 100

if protsent < 50:
    print("Joo rohkem vett, keha vajab seda!")
elif protsent < 100:
    print("Tubli, jätka samas vaimus!")
else:
    print("Suurepärane! Oled oma päevase eesmärgi täitnud!")
