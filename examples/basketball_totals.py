"""Read a fictional basketball totals board with the personal Discord renderer."""
import argparse

from oddscore import build_line_embed, render_embed_text


def example_event():
    return {
        "sport_key": "basketball_example",
        "home_team": "Comets",
        "away_team": "Owls",
        "bookmakers": [
            {"title": "North", "markets": [{"key": "totals", "outcomes": [
                {"name": "Over", "point": 224.5, "price": -108},
                {"name": "Under", "point": 225.5, "price": -112},
            ]}]},
            {"title": "South", "markets": [{"key": "totals", "outcomes": [
                {"name": "Under", "point": 224.5, "price": 100},
            ]}]},
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--score", nargs=2, type=int, metavar=("OWLS", "COMETS"),
                        default=[113, 112], help="final scores in this fictional game")
    args = parser.parse_args()
    if min(args.score) < 0:
        parser.error("enter two nonnegative scores")
    event = example_event()
    print("Fictional basketball game and example prices")
    print(render_embed_text(build_line_embed(event)))
    total = sum(args.score)
    print("Owls %d, Comets %d. Combined points: %d." % (*args.score, total))
    for book in event["bookmakers"]:
        for row in book["markets"][0]["outcomes"]:
            point = row["point"]
            position = "above" if total > point else "below" if total < point else "equal to"
            print("%s %s %s: %d is %s the line." % (book["title"], row["name"], point, total, position))


if __name__ == "__main__":
    main()
