import random

def toonWoord(woord, geradenletters):
    resultaat = " "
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


