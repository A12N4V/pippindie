<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/cover-dark.png"><img src="assets/cover-light.png" width="360" alt="Pippindie: the title above a 6 by 6 board of orange and blue dice"></picture>
</p>

<p align="center">
  <a href="https://a12n4v.github.io/pippindie"><b>Play</b></a> &nbsp;·&nbsp;
  <a href="RULES.md">Rules</a> &nbsp;·&nbsp;
  <a href="https://github.com/A12N4V/pippindie/issues/new/choose">Report or suggest</a>
</p>

---

A small dice duel for two players on one screen. Each turn you get two dice. Keep one, and your opponent gets the other. Place your die on the 6 × 6 board, and it captures any touching enemy die it beats. When the board is full, whoever owns more tiles wins.

You can't control the roll, but you can control what your opponent gets. A game takes about three minutes.

## Rulebook

<table>
<tr>
<td align="center" width="25%"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/rule-pick-dark.svg"><img src="assets/rule-pick-light.svg" width="100%" alt="You get two dice"></picture><br><sub><b>You get 2 dice.</b> Pick one and place it on any empty tile.</sub></td>
<td align="center" width="25%"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/rule-pass-dark.svg"><img src="assets/rule-pass-light.svg" width="100%" alt="Pass the leftover die"></picture><br><sub><b>Pass the leftover die.</b> Your opponent gets it plus a fresh roll.</sub></td>
<td align="center" width="25%"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/rule-flip-dark.svg"><img src="assets/rule-flip-light.svg" width="100%" alt="Higher flips touching lower dice"></picture><br><sub><b>Flip.</b> Enemy dice above, below, left or right that are lower than yours become yours. Ties stay.</sub></td>
<td align="center" width="25%"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/rule-one-dark.svg"><img src="assets/rule-one-light.svg" width="100%" alt="A one flips a six"></picture><br><sub><b>1 beats 6.</b> The only way to flip a 6.</sub></td>
</tr>
</table>

Only the die you just placed flips anything. Flipped dice don't set off more flips.

## Winning

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/win-dark.svg"><img src="assets/win-light.svg" width="560" alt="Orange wins 20 to 16, and orange also wins an 18 to 18 tie"></picture></p>

When all 36 tiles are filled, the color with the most tiles wins. Orange always goes first, and orange wins a tie.

The full rules, about a page long, are in [RULES.md](RULES.md).

For tactics, the odds behind each pass, practice puzzles and other ways to play, read the [strategy guide](https://a12n4v.github.io/pippindie/strategy/).

## Play

- **Online:** [a12n4v.github.io/pippindie](https://a12n4v.github.io/pippindie)
- **Offline:** download `index.html` and open it. The game is a single file with no build step.

| | |
|---|---|
| Click a tile | place your die |
| `1` `2` or `←` `→` | choose a die |
| `Space` | swap dice |
| Top-right buttons | play vs bot, rules, light / dark, new game |

Hovering over an empty tile shows which dice that move would flip. On touch screens, tap once to see this preview and tap again to place.

## Issues

Every issue form applies its labels automatically, so you only have to choose the form that fits.

| Kind | Use it for |
|---|---|
| ![](https://img.shields.io/badge/kind-bug-ff4a1c) | something is broken |
| ![](https://img.shields.io/badge/kind-idea-ff7a4f) | a new feature or mode |
| ![](https://img.shields.io/badge/kind-rules-e0381a) | balance and rule changes |
| ![](https://img.shields.io/badge/kind-design-ffa37f) | how it looks or feels |

Labels come in four groups, one from each: **kind** (what the issue is), **area** (`board`, `dice`, `bot`, `ui`, `docs`), **status** (`needs triage` → `ready` or `blocked`) and **size** (`tiny`, `small`, `large`).

## Develop

`index.html` contains the whole game. The README graphics are generated with:

```bash
python3 tools/build_svgs.py
```

<sub>MIT</sub>
