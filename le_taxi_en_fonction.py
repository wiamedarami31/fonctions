def prix_course(compteur, heure):
    if heure>=20 or heure<6:
        return compteur*1.5
    else:
        return compteur


assert prix_course(10,21)==15
assert prix_course(10,9)==10
assert prix_course(10,2)==15

print("Tout va bien")



 
      







        