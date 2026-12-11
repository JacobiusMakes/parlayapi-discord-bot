"""Verify each total side is displayed with its own point in the Discord embed."""
import unittest

from oddscore import build_line_embed


def displayed_totals(outcomes):
    event = {
        "home_team": "Comets", "away_team": "Owls",
        "bookmakers": [{"title": "North", "markets": [{"key": "totals", "outcomes": outcomes}]}],
    }
    text = build_line_embed(event)["description"]
    row = next(line for line in text.splitlines() if line.startswith("North"))
    return row.split()[2:]


class BasketballTotalTests(unittest.TestCase):
    def test_two_distinct_thresholds_and_reversed_order(self):
        rows = [{"name": "Over", "point": 224.5, "price": -108},
                {"name": "Under", "point": 225.5, "price": -112}]
        for outcomes in (rows, list(reversed(rows))):
            self.assertEqual(displayed_totals(outcomes), ["224.5", "-108", "225.5", "-112"])

    def test_single_side_and_quarter_point(self):
        self.assertEqual(displayed_totals([{"name": "Under", "point": "225.25", "price": 103}]),
                         ["-", "225.25", "+103"])

    def test_multiple_thresholds_on_one_side(self):
        rows = [{"name": "Over", "point": 224.5, "price": -108},
                {"name": "Over", "point": 225.5, "price": 100},
                {"name": "Under", "point": 225.5, "price": -112}]
        self.assertEqual(displayed_totals(rows), ["multiple", "225.5", "-112"])

    def test_missing_or_invalid_values_leave_other_side_visible(self):
        under = {"name": "Under", "point": 225.5, "price": -112}
        for bad_point in (None, False, "nan", "inf", "x"):
            with self.subTest(point=bad_point):
                rows = [{"name": "Over", "price": 110, "point": bad_point}, under]
                self.assertEqual(displayed_totals(rows), ["-", "225.5", "-112"])
        for bad_price in (None, True, 0, -1, "inf", "nan", "x"):
            with self.subTest(price=bad_price):
                rows = [{"name": "Over", "point": 224.5, "price": bad_price}, under]
                self.assertEqual(displayed_totals(rows), ["224.5", "?", "225.5", "-112"])
