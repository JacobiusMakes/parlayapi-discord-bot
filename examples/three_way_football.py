"""Offline, fictional soccer moneyline for the personal Discord assistant."""
from oddscore import build_odds_embed, render_embed_text


def fictional_match():
    home = "Valley FC"
    away = "Harbor United"
    books = []
    for name, away_price, home_price, draw_price in (
        ("North", 210, 135, 230),
        ("River", 200, 140, 245),
        ("Park", 220, 130, None),
    ):
        outcomes = [
            {"name": home, "price": home_price},
            {"name": away, "price": away_price},
        ]
        if draw_price is not None:
            outcomes.insert(1, {"name": "Draw", "price": draw_price})
        books.append({"title": name, "markets": [{"key": "h2h", "outcomes": outcomes}]})
    return {
        "sport_key": "soccer_example",
        "home_team": home,
        "away_team": away,
        "commence_time": "2026-06-20T19:00:00Z",
        "bookmakers": books,
    }


def main():
    print("Fictional soccer match and example prices")
    print(render_embed_text(build_odds_embed(fictional_match())))


if __name__ == "__main__":
    main()
