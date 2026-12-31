def prix_course(prix, heure):
    if prix < 0 or heure < 0 or heure > 23:
        return None

    elif heure >= 20 or heure < 6:
        return prix * 1.5

    else:
        return prix


assert prix_course(10, 9) == 10
assert prix_course(10, 20) == 15
assert prix_course(10, 5) == 15


print("Tout va bien !")