from agenda import trier_par_dates
from datetime import datetime
from evenement import Evenement


def test_trier_par_dates():
    a = Evenement("TD", datetime(2026, 12, 15, 8), datetime(2026, 12, 15, 10))
    b = Evenement("Cours", datetime(2026, 12, 14, 14), datetime(2026, 12, 14, 16))
    c = Evenement("TP", datetime(2026, 12, 14, 16), datetime(2026, 12, 14, 18))
    assert trier_par_dates([c, a, b]) == [b, c, a]