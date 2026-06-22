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

# wij hebben als eigen toevoeging de speler een extra kans gegeven mits hij de som goed oplost
# hiervoor hebben wij Ai gebruikt ter inspiratie
if toonWoord(woord, geradenletters) != woord and beurten == 0:
    print("Je hebt geen beurten meer.")
    print("Los deze som op voor 1 extra beurt.")

    getal1 = random.randint(1, 10)
    getal2 = random.randint(1, 10)

    antwoord = int(input(str(getal1) + " + " + str(getal2) + " = "))
    if antwoord == getal1 + getal2:
        print("Goed gedaan! Je krijgt 1 extra beurt.")
        beurten = 1

        while beurten > 0:
            huidigeStand = toonWoord(woord, geradenletters)
            print("woord:", huidigeStand)
            if huidigeStand == woord:
                print()
                print("Gefeliciteerd, Je hebt het woord geraden!")
                break
            letter = input("raad een letter: ")
            letter = letter.lower()
            geradenletters.append(letter)
            if letter in woord:
                print("Goed geraden!")
            else:
                print("Deze letter zit niet in het woord.")
                beurten = beurten - 1

        if toonWoord(woord, geradenletters) != woord and beurten == 0:
            print("Helaas, het woord was: " + woord)
    else:
        print("Fout! Het woord was: " + woord)
