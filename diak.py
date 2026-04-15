class Diak:
    def __init__(self, nev, osztaly, atlag):
        self.nev = nev
        self.osztaly = int(osztaly[0:2])
        self.atlag = float(atlag)



fajl = open("diak.txt", "r", encoding="utf-8")
diakok = []

for sor in fajl:
    sor = sor.strip()
    adatok = sor.split(";")
    
    nev = adatok[0]
    osztaly = adatok[1]
    atlag = adatok[2]

    uj_diak = Diak(nev, osztaly, atlag)
    diakok.append(uj_diak)

fajl.close()

print("Csoport létszám:", len(diakok))


osszeg = 0
for d in diakok:
    osszeg = osszeg + d.atlag

atlag = osszeg / len(diakok)
print("Csoportátlag:", round(atlag, 2))

legjobb = diakok[0]

for d in diakok:
    if d.atlag > legjobb.atlag:
        legjobb = d

print("Legjobb tanuló:", legjobb.nev, "-", legjobb.atlag)

van9 = False
van10 = False
van11 = False
van12 = False

for d in diakok:
    if d.osztaly == 9:
        van9 = True
    if d.osztaly == 10:
        van10 = True
    if d.osztaly == 11:
        van11 = True
    if d.osztaly == 12:
        van12 = True


print("Hiányzó évfolyam:")

if van9 == False:
    print("9")
if van10 == False:
    print("10")
if van11 == False:
    print("11")
if van12 == False:
    print("12")

if van9 and van10 and van11 and van12:
    print("Mindegyik évfolyam van")    