from datetime import datetime
import pytest
from evenement import verifier_horaires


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