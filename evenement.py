def verifier_horaires(debut, fin):
    if debut >= fin:
        raise ValueError("Plage invalide : le début doit précéder la fin")