# Read a three-way soccer moneyline

Harbor United are away at Valley FC. Which bookmaker posted the highest American price on the draw? This fictional match is the same example you can run locally.

| Book | Harbor win (away) | Valley win (home) | Draw |
| --- | ---: | ---: | ---: |
| North | +210 | +135 | +230 |
| River | +200 | +140 | +245 |
| Park | +220 | +130 | — |
| Best shown | +220 | +140 | +245 |

River has the highest available draw price at **+245**. Park supplies both team prices and no draw quote. The dash means the example has no usable price for that selection. Each column finds its highest price independently among the displayed bookmakers.

## Run the example

[Download the Python preview](https://github.com/JacobiusMakes/parlayapi-discord-bot/releases/download/v2.1.0/football-preview.pyz) and run it with Python 3.9 or later.

```sh
python3 football-preview.pyz
```

The download runs entirely offline. It contains the [fictional match](../examples/three_way_football.py) and the same [moneyline renderer](../oddscore.py) used by the owner’s private Discord reply. From the repository root you can also run `python3 -m examples.three_way_football`.

## Read a current sample

Open the [public odds preview](https://parlay-api.com/try?utm_source=github&utm_medium=example&utm_campaign=discord_personal&utm_content=soccer_draw), choose **Soccer (EPL)**, and inspect a bookmaker’s moneyline. The [public EPL JSON](https://parlay-api.com/v1/try/soccer_epl/odds) exposes the individual outcome names and prices for up to five events. Read the selection name before comparing prices across books. The current sample depends on what the feed returns.

To run the bot in Discord, follow the [personal setup instructions](../README.md#quick-start). Each bot requires its owner’s Discord user ID. The owner receives their response privately.
