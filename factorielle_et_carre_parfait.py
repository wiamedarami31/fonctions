def factorielle(n):
    resultat = 1

    for i in range(1, n + 1):
        resultat = resultat * i

    return resultat

n = int(input("Entrer un nombre : "))  
def est_carre_parfait(nombre):
    i = 0
    while i * i <= nombre:
        if i * i == nombre:
            return True
        i = i + 1

    return False

print("Factorielle :", factorielle(n))
print("Carré parfait :", est_carre_parfait(n))