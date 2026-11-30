# Defend Your Weirdest Food Combo in One Line

[![make.fun](https://make.fun/badge/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870.svg?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870)](https://make.fun/competitions/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870)
[![Rank](https://make.fun/badge/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870/indra260/weirdest-food-combo/rank.svg?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870)](https://make.fun/competitions/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870)
[![Reward](https://make.fun/badge/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870/indra260/weirdest-food-combo/reward.svg?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870)](https://make.fun/competitions/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870)

Entry for the [make.fun](https://make.fun) bounty **Defend Your Weirdest Food Combo in One Line** (`u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870`): defend a strange food pairing in a single line under 200 characters, arguing the case on flavor logic, not just naming the pair.

## The entry

> Soy sauce on vanilla ice cream isn't a prank, it's salted caramel that studied abroad: salt sharpens the sweet, umami deepens it, and the vanilla tastes more like itself.

**170 characters** (gate: 1–199).

## Why this combo

Soy sauce on vanilla ice cream is a real thing — soy-sauce soft serve is sold in Japan — but it still reads as a prank to most people, which is exactly what the brief asks for. The defense argues on flavor logic, not vibes: salt is the classic sweet-sharpener (the salted-caramel move), and soy sauce's umami and dark, almost molasses-like depth do caramel's job from a savory direction. The joke ("salted caramel that studied abroad") lands the same point the argument makes. It deliberately avoids the brief's own examples (pickles in a milkshake, ketchup on eggs, cereal with orange juice), which the field of 173 entries is likely to saturate.

## How it works

`main.py` is deterministic, stdlib-only, and makes no network calls. It writes the entry to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set) and exits non-zero if the text falls outside the 1–199 character gate.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Or with a custom output directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
