import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import oddscore as oc


class RefusalWordsTests(unittest.TestCase):
    def test_out_of_credits_is_plain_words(self):
        msg = oc.error_message(403, {"detail": {
            "error": "OUT_OF_USAGE_CREDITS", "message": "Monthly credit limit reached.",
            "credits_reset_at": "2027-01-01T00:00:00Z"}})
        self.assertIn("Not enough credits", msg)
        self.assertIn("2027-01-01", msg)
        self.assertNotIn("{", msg)

    def test_demo_limit_does_not_promise_a_minute(self):
        msg = oc.error_message(429, {"error": "demo_rate_limit", "message": "capped"})
        self.assertIn("within an hour", msg)
        self.assertIn(oc.SIGNUP_URL, msg)

    def test_nested_message_is_not_printed_as_a_dict(self):
        msg = oc.error_message(429, {"detail": {
            "error": "EXCEEDED_FREQ_LIMIT", "message": "Slow down."}})
        self.assertIn("429", msg)
        self.assertNotIn("Slow down.", msg)
        self.assertNotIn("{", msg)


class EmptyAndDemoTests(unittest.TestCase):
    def test_college_sports_work_without_a_key(self):
        oc._cache.clear()
        for sport in ("americanfootball_ncaaf", "basketball_ncaab"):
            with patch.object(oc, "api_get", return_value={"events": [], "try_sport": "basketball_nba"}):
                events, notice = oc.fetch_odds(sport, "h2h", None)
            msg = oc.no_match_message(events, "duke", sport, False, notice)
            self.assertIn("off-season", msg)
            self.assertIn("basketball_nba", msg)
        oc._cache.clear()

    def test_no_match_names_listed_games(self):
        events = [{"home_team": "Comets", "away_team": "Owls"}]
        msg = oc.no_match_message(events, "lions", "basketball_nba", True)
        self.assertIn("Owls @ Comets", msg)
        self.assertNotIn("keyless", msg)

    def test_major_books_are_not_cut_by_feed_order(self):
        books = [{"key": "b%d" % i, "title": "B%d" % i, "markets": [{"key": "h2h", "outcomes": []}]}
                 for i in range(8)]
        books.append({"key": "fanduel", "title": "FanDuel", "markets": [{"key": "h2h", "outcomes": []}]})
        text = oc.build_odds_embed({"bookmakers": books})["description"]
        self.assertIn("FanDuel", text)


if __name__ == "__main__":
    unittest.main()
