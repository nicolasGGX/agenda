def debut(event):
    return event.debut


def trier_par_dates(evenements):
    return sorted(evenements, key=debut)


def se_chevauchent(a, b):
    return not(a.fin <= b.debut or b.fin <= a.debut)


def trouver_conflits(evenements, nouvel):
    conflits = []
    for evenement in evenements:
        if se_chevauchent(evenement, nouvel):
            conflits.append(evenement)
    return conflits