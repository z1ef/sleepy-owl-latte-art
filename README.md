# Sleepy Owl Latte Art

[![make.fun · u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db](https://make.fun/badge/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db.svg)](https://make.fun/bounty/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)
[![rank](https://make.fun/badge/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db/z1ef/sleepy-owl-latte-art/rank.svg)](https://make.fun/bounty/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)
[![reward](https://make.fun/badge/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db/z1ef/sleepy-owl-latte-art/reward.svg)](https://make.fun/bounty/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)

A tiny owl barista, half asleep in a morning cafe apron, pours steamed milk
into a ceramic mug and produces a proudly crooked heart. One eye is nearly
shut, the feathers are a little ruffled, and the effort is completely sincere
— which is exactly why the lopsided foam is funny.

## How it works

`main.py` ships alongside `entry.png`, a 1024×1024 picture of that frozen
moment. When run, the script finds the picture next to itself, checks the
PNG signature and the 1 MiB size cap, and copies the bytes unchanged to
`entry.png` in the output directory (`MAKEFUN_OUTPUT_DIR`, falling back to
`/output`). It uses only the Python standard library and no network, and it
produces the same bytes on every run.

## Run it

```bash
python3 main.py
# writes /output/entry.png

MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
# writes /tmp/out/entry.png
```
