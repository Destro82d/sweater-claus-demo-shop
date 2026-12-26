# sweater-claus-demo-shop

Seeded demo repo for [Sweater Claus](https://github.com/Destro82d/sweater-claus),
a Fly.io Hack-mas agent. It contains one labelled bug:
`apply_discount(100, 10)` returns -900 instead of 90 (percent not scaled),
and a failing test suite that proves it.

Sweater Claus picks up the labelled issue, reproduces the failure, fixes the
code, proves tests green, and opens a PR — through the Sprites GitHub
connector, so the token never sits on the Sprite.

Run tests: `python3 -m unittest -v` (fails until the fix PR lands).
