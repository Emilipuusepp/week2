perekonna_nimi = input("Sisesta oma perekonnanimi: ")
sugu = input("Sisesta oma sugu (m/n): ")

if sugu.lower() == "m":
    tervitus = f"Tere, härra {perekonna_nimi}!"
elif sugu.lower() == "n":
    tervitus = f"Tere, proua {perekonna_nimi}!"
else:
    tervitus = f"Tere tulemast, {perekonna_nimi}! (sugu ei olegi tähtis)."

print(tervitus)