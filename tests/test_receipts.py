import io
import json
import unittest
import urllib.error
from unittest.mock import patch

import oddscore as oc


class RefusalTests(unittest.TestCase):
    def test_not_enough_for_this_call_is_not_zero(self):
        for code in ["OUT_OF_USAGE_CREDITS", "CREDIT_LIMIT_REACHED"]:
            msg = oc.error_message(403, {"detail": {"error": code, "credits_remaining": 1,
                                   "credits_reset_at": "2027-01-01T00:00:00Z"}})
            self.assertIn("2027-01-01", msg)
            self.assertIn("/line", msg)
            self.assertIn("/odds", msg)
            self.assertIn("https://parlay-api.com/upgrade", msg)
            self.assertNotIn("used up", msg)

    def test_unknown_reset_and_billing_never_echo_private_fields(self):
        for status, code in [(402, "BILLING_PAST_DUE_SOFT_CAP"), (402, "OUT_OF_USAGE_CREDITS"),
                             (403, "OUT_OF_USAGE_CREDITS"), (403, "unknown"), (429, "limit"),
                             (500, "failure"), (400, "invalid")]:
            for reset in ("PRIVATE123", "2027-02-31T00:00:00Z", "2027-01-01PRIVATE123"):
                info = {"error": code, "credits_reset_at": reset,
                        "invoice_url": "https://example.invalid/PRIVATE123",
                        "message": "See https://example.invalid/PRIVATE123"}
                for body in [info, {"detail": info}]:
                    msg = oc.error_message(status, body)
                    self.assertNotIn("PRIVATE", msg)
                    self.assertNotIn("2027-", msg)
                    if status == 402:
                        self.assertIn("/upgrade", msg)
                        self.assertNotIn("/pricing", msg)

    def test_no_private_text_or_second_request(self):
        for failure in [urllib.error.URLError("PRIVATE"),
                        urllib.error.HTTPError("https://example.invalid/", 402, "private", {},
                                               io.BytesIO(json.dumps({"message": "PRIVATE"}).encode()))]:
            with patch("urllib.request.urlopen", side_effect=failure) as send:
                with self.assertRaises(oc.ApiError) as result:
                    oc.api_get("/example", api_key="PRIVATE")
                send.assert_called_once()
                self.assertNotIn("PRIVATE", str(result.exception))

    def test_demo_line_offers_both_monthly_options_without_a_request(self):
        oc._cache.clear()
        with patch.object(oc, "api_get") as send:
            with self.assertRaises(oc.ApiError) as result:
                oc.fetch_odds("basketball_nba", "spreads,totals", None)
            send.assert_not_called()
        text = str(result.exception)
        self.assertIn("600 credits", text)
        self.assertIn("1,200 credits", text)
        self.assertIn("utm_content=free", text)
        self.assertIn("tier=starter&billing_interval=month", text)
        self.assertEqual(text.count("utm_campaign=discord_line_trial"), 2)

    def test_payment_alert_overrides_credit_guidance(self):
        msg = oc.error_message(403, {"detail": {"error": "OUT_OF_USAGE_CREDITS",
                                                "payment_failed": True, "message": "PRIVATE"}})
        self.assertIn("/upgrade", msg)
        self.assertNotIn("PRIVATE", msg)
        self.assertNotIn("/line", msg)
