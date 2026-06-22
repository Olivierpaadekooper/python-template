import random

def toonWoord(woord, geradenletters):
    resultaat = ""
    for letter in woord:
        if letter in geradenletters:
            resultaat = resultaat + letter
        else :
          resultaat = resultaat + "-"

    return resultaat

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

beurten = 5
geradenletters = []

print("galgje") 
print("je hebt " + str(beurten) + " beurten.")
print("het woord heeft " + str(len(woord)) + " letters.")
print()

#ai gebruikt om bug te fixen
while beurten > 0:
    huidigeStand = toonWoord(woord, geradenletters)
    print("woord:", huidigeStand)
    if huidigeStand == woord:
        print()
        print("Gefeliciteerd, u heeft gewonnen!")
        break
        
# ai gebruikt om bug te fixen
    letter = input("raad een letter of het hele woord: ")
    letter = letter.lower()
    if letter == woord:
        print()
        print("Gefeliciteerd, u heeft gewonnen!")
        break
    geradenletters.append(letter)
    if letter in woord:
        print("goed geraden")
    else  :
        print("fout geraden")
        beurten = beurten - 1
        print("Beurten over:", beurten)
        print()

if toonWoord(woord,geradenletters) != woord and beurten == 0:
    print("je hebt verloren!")
    print()
    getal1 = random.randint(1, 20)
    getal2 = random.randint(1, 20)
    antwoord = getal1 + getal2
    print("Los deze rekensom op voor 1 extra poging:")
    print(str(getal1) + " + " + str(getal2) + " = ?")
    invoer = int(input("Jouw antwoord: "))
    if invoer == antwoord:
        print("Goed! Je krijgt nog 1 poging.")
        print()
        laatste_poging = input("Raad het woord: ").lower()
        if laatste_poging == woord:
            print()
            print("Gefeliciteerd, u heeft gewonnen!")
        else:
            print("Helaas, dat was niet goed.")
            print("Het woord was: " + woord)
    else:
        print("Fout! Het juiste antwoord was " + str(antwoord) + ".")
        print("Het woord was: " + woord)
        