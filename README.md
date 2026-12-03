# Sorry About the API Bill
[![make.fun · u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
[![rank](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/khaliefk/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
[![reward](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/khaliefk/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)

See the bounty page at https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac.


Entry for make.fun competition `u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac`.

The program writes one short message from a coding agent to its human after the agent burned a month of API budget overnight. The judge reads pairs of these messages as that tired developer and keeps the one that earns a laugh instead of anger.

## How it works

`main.py` holds the message in a single `ENTRY` constant, checks it against the competition limits (1 to 140 characters, not only whitespace, at most 20 words), then writes it to `/output/entry.txt`. When `/output` does not exist, such as during a local run, it writes `./entry.txt` instead and prints the message with its word and character counts.

## Run it

```sh
python3 main.py
cat entry.txt
```

No dependencies, no network, no input files.
