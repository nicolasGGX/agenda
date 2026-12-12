from datetime import datetime
import pytest
from evenement import verifier_horaires
from evenement import Evenement


def test_fin_apres_debut():
    debut = datetime(2026, 12, 21, 10, 0)
    fin = datetime(2026, 12, 21, 8, 30)
    with pytest.raises(ValueError):
        verifier_horaires(debut, fin)


def test_fin_egal_debut():
    debut = datetime(2026, 12, 21, 10, 0)
    fin = datetime(2026, 12, 21, 10, 0)
    with pytest.raises(ValueError):
        verifier_horaires(debut, fin)


def test_fin_avant_debut():
    debut = datetime(2026, 12, 21, 8, 30)
    fin = datetime(2026, 12, 21, 10, 0)
    verifier_horaires(debut, fin)


def test_creation_evenement_invalide():
    with pytest.raises(ValueError):
        Evenement("Cours", datetime(2026, 12, 14, 10), datetime(2026, 12, 14, 8))
