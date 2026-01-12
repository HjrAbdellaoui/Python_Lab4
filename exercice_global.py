def saisir_notes(seuil=10, max_edud=10):
    compteur = 0
    notes = []

    while compteur < max_edud:
        entree = input("Entrez une note ou 'stop' : ").strip()
        compteur += 1
        if entree.lower() == "stop":
            break
        try:
            note = float(entree)
            notes.append(note)
        except ValueError:
            print("Valeur incorrecte, merci d'entrer un nombre.")
            continue

    for index, note in enumerate(notes, start=1):
        statut = "Admis" if note >= seuil else "Refusé"
        print(f"Étudiant {index} : note {note} → {statut}")

    somme = 0
    for note in notes:
        somme += note
    moyen = somme / len(notes)
    print(f"La moyen  {moyen}")

    if moyen >= 16:
        print("Mention Très Bien")
    elif moyen >= 14:
        print("Mention Bien")
    elif moyen >= 12:
        print("Mention Assez Bien")
    elif moyen >= seuil:
        print("Mention passable")
    else :
        print("Mention : refusè")

saisir_notes()