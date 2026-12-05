from datetime import date
from unittest import TestCase
from unittest.mock import patch
import update_data as u


class Standings(TestCase):
    previous = dict(year=2026, wins=93, losses=68)

    @patch.object(u, "fetch_current_record", side_effect=[None, (93, 68)])
    def test_before_opening_day(self, _):
        self.assertEqual(u.checked_record(date(2027, 3, 1), self.previous)["year"], 2026)

    @patch.object(u, "fetch_current_record", return_value=(0, 1))
    def test_new_season(self, _):
        self.assertEqual(u.checked_record(date(2027, 4, 1), self.previous)["year"], 2027)

    @patch.object(u, "fetch_current_record", side_effect=[None, (38, 26)])
    def test_missing_or_regressed(self, _):
        for i in range(2):
            with self.assertRaises(ValueError):
                u.checked_record(date(2026, 12, 5), self.previous)
