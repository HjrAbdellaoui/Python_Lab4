seuil = 10

try:
    note = float(input("Entrez la note de l'étudiant : "))
except ValueError:
    print("Saisie invalide.")
    exit(1)

if note < 0 or note > 20:
    print("La note doit être comprise entre 0 et 20.")
    exit(1)

if note >= 16:
    print("Admis — Mention Très Bien")
elif note >= 14:
    print("Admis — Mention Bien")
elif note >= 12:
    print("Admis — Mention Assez Bien")
elif note >= seuil:
    print("Admis")
elif note >= 7:
    print("Rattrapage")
else:
    print("Refusé")
