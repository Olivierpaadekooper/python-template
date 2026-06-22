import random

def toonWoord(woord, geradenletters):
    resultaat = ""
    for letter in woord:
        if letter in geradenletters:
            resultaat = resultaat + letter
        else:
            resultaat = resultaat + "-"
    return resultaat

# woorden van de informatica lijst die in de opdracht stonden
woorden = [
    "informatica",
    "informatiekunde",
    "spelletje",
    "aardigheidje",
    "scholier",
    "fotografie",
    "waardebepaling",
    "specialiteit",
    "verzekering",
    "universiteit",
    "heesterperk"
]

woord = random.choice(woorden)

# Spel loopt zolang er beurten zijn
beurten = 5
geradenletters = []

print("galgje")
print("je hebt " + str(beurten) + " beurten.")
print("het woord heeft " + str(len(woord)) + " letters.")
print()

# Controleren of de speler gewonnen heeft
while beurten > 0:
    # ai gebruikt voor een bug fix
    huidigeStand = toonWoord(woord, geradenletters)
    print("woord:", huidigeStand)
    if huidigeStand == woord:
        print()
        print("Gefeliciteerd, u heeft gewonnen!")
        break

    letter = input("raad een letter of het hele woord: ")
    letter = letter.lower()
    if letter == woord:
        print()
        print("Gefeliciteerd, u heeft gewonnen!")
        break
   # ai gebruikt voor een bug fix
    geradenletters.append(letter)
    if letter in woord:
        print("goed geraden")
    else:
        print("fout geraden")
        beurten = beurten - 1
        print("Beurten over:", beurten)
        print()


