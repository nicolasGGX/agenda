def debut(event):
    return event.debut

def trier_par_dates(evenements):
    return sorted(evenements, key=debut)