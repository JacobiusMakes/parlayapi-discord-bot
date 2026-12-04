import unittest

from examples.three_way_football import fictional_match
from oddscore import build_odds_embed


def table(event, **kwargs):
    description = build_odds_embed(event, **kwargs)["description"]
    return [line.split() for line in description.split("```")[1].strip().splitlines()]


class TestThreeWayMoneyline(unittest.TestCase):
    def test_named_outcomes_and_best_across_displayed_books(self):
        self.assertEqual(table(fictional_match()), [
            ["Book", "Away", "Home", "Draw"],
            ["North", "+210", "+135", "+230"],
            ["River", "+200", "+140", "+245"],
            ["Park", "+220", "+130", "-"],
            ["Best", "+220", "+140", "+245"],
        ])
        self.assertEqual(table(fictional_match(), max_books=1)[-1],
                         ["Best", "+210", "+135", "+230"])

    def test_soccer_with_no_draw_quotes(self):
        event = fictional_match()
        event["bookmakers"] = event["bookmakers"][2:]
        self.assertEqual(table(event)[0][-1], "Draw")
        self.assertEqual(table(event)[-1][-1], "-")

    def test_two_way_layout_and_explicit_third_outcome(self):
        event = fictional_match()
        event["sport_key"] = "icehockey_nhl"
        self.assertEqual(table(event)[0][-1], "Draw")
        event["bookmakers"] = event["bookmakers"][2:]
        self.assertEqual(table(event)[0], ["Book", "Away", "Home"])

    def test_draw_alias_and_unusable_or_ambiguous_prices(self):
        for raw in [None, True, "broken", float("nan"), float("inf"), 2.45]:
            with self.subTest(raw=raw):
                event = fictional_match()
                event["bookmakers"][0]["markets"][0]["outcomes"][1] = {"name": " tie ", "price": raw}
                self.assertEqual(table(event)[1][-1], "-")
        event = fictional_match()
        candidates = event["bookmakers"][0]["markets"][0]["outcomes"]
        candidates[1] = {"name": " Tie ", "price": "+255"}
        self.assertEqual(table(event)[-1][-1], "+255")
        candidates.append({"name": "Draw", "price": 999})
        self.assertEqual(table(event)[1][-1], "-")
        self.assertEqual(table(event)[-1][-1], "+245")
