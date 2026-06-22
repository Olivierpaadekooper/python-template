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

while beurten > 0:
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
    geradenletters.append(letter)
    if letter in woord:
        print("goed geraden")
    else  :
        print("fout geraden")
        beurten = beurten - 1
        print("Beurten over:", beurten)
        print()

if toonWoord(woord,geradenletters) != woord and beurten == 0:
    print("je hebt verloren")
    print("het woord was" + woord)
        