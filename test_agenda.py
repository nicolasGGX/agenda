from datetime import datetime
import pytest
from agenda import trier_par_dates, se_chevauchent, trouver_conflits
from evenement import Evenement


def test_trier_par_dates():
    a = Evenement("TD", datetime(2026, 12, 15, 8), datetime(2026, 12, 15, 10))
    b = Evenement("Cours", datetime(2026, 12, 14, 14), datetime(2026, 12, 14, 16))
    c = Evenement("TP", datetime(2026, 12, 14, 16), datetime(2026, 12, 14, 18))
    assert trier_par_dates([c, a, b]) == [b, c, a]


def ev(h_debut, h_fin):
    return Evenement("event", datetime(2026, 12, 14, h_debut), datetime(2026, 12, 14, h_fin))


@pytest.mark.parametrize("a, b, attendu", [
    (ev(1, 2), ev(3, 4), False),
    (ev(1, 3), ev(2, 4), True),
    (ev(1, 4), ev(2, 3), True),
    (ev(1, 2), ev(2, 3), False),
    (ev(1, 2), ev(1, 2), True)
])
def test_se_chevauchent(a, b, attendu):
    assert se_chevauchent(a, b) == attendu
    assert se_chevauchent(b, a) == attendu


@pytest.mark.parametrize("evenement, nouvel, attendu", [
    ([], ev(3, 4), []),
    ([ev(1, 2), ev(3, 4), ev(5,6)], ev(7, 8), []),
    ([ev(1, 2), ev(3, 4), ev(5,6)], ev(5, 8), [ev(5,6)]),
    ([ev(1, 2), ev(3, 4), ev(5,6)], ev(3, 8), [ev(3, 4), ev(5,6)])
])
def test_trouver_conflits(evenement, nouvel, attendu):
    assert trouver_conflits(evenement, nouvel) == attendu