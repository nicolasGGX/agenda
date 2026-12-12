from dataclasses import dataclass
from datetime import datetime


def verifier_horaires(debut, fin):
    if debut >= fin:
        raise ValueError("Plage invalide : le début doit précéder la fin")

@dataclass
class Evenement:
    nom: str
    debut: datetime
    fin: datetime
    lieu: str = ""
    description: str = ""


    def __post_init__(self):
        verifier_horaires(self.debut, self.fin)
