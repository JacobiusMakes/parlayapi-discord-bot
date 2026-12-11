# The final is 113–112. Which Under did you see?

The Owls beat the Comets by one in this fictional basketball game. That makes 225 combined points. North showed **Under 225.5 at −112**. South showed **Under 224.5 at +100**. The same final lands below North’s line and above South’s. The number after “Under” changes the question.

| Book | Over line | Over price | Under line | Under price |
| --- | ---: | ---: | ---: | ---: |
| North | 224.5 | −108 | 225.5 | −112 |
| South | — | — | 224.5 | +100 |

North’s two thresholds also differ. At 225 points the score is above its Over line and below its Under line. South supplied only an Under. Each price belongs to the side and threshold on its own row in the source data.

## Try a different final

[Download the basketball example for Python 3.9 or later](https://github.com/JacobiusMakes/parlayapi-discord-bot/releases/download/v2.2.0/basketball-totals.pyz). Run these commands in the folder where you saved it. Both work offline and use the same renderer as the private Discord command.

```sh
python3 basketball-totals.pyz
python3 basketball-totals.pyz --score 114 112
```

The second final has 226 combined points. It clears North’s 225.5 Under line by half a point. Both displayed Under thresholds are now below the final. The example compares scores with fictional thresholds. It makes no assumption about accepted wagers or a book’s settlement rules.

From a source checkout, run `python3 -m examples.basketball_totals --score 114 112`. The [example source](../examples/basketball_totals.py) includes both books’ complete input rows.

## Read your own board

On a personal installation, use `/line` to request the available spreads and totals for your selected team and sport. Each book has separate Over and Under columns. A dash means the example has no usable line for that side. A question mark means the line is present and the price is missing or invalid. “Multiple” means the selected market contains several rows on that side. Check the underlying rows to choose a threshold.

The keyless public preview covers moneylines. For a private totals evaluation, check your sport, plan and request costs, then use your own API key in your personal bot. [Check current plans](https://parlay-api.com/pricing) · [Create a research account](https://parlay-api.com/signup?utm_source=github&utm_medium=example&utm_campaign=discord_personal&utm_content=basketball_totals)
