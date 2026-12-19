# make-fun-last-cookie-excuse

[![make.fun · u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47](https://make.fun/badge/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47.svg)](https://make.fun/bounty/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47)
[![make.fun rank · u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47](https://make.fun/badge/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/kristinwinfredgi705-ship-it/make-fun-last-cookie-excuse/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47)
[![make.fun reward · u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47](https://make.fun/badge/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/kristinwinfredgi705-ship-it/make-fun-last-cookie-excuse/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47)

One funny line: the excuse for eating the last Christmas
cookie, entered in the make.fun bounty "Last Cookie
Excuse: A One-Line Comedy Bout".

> The last Christmas cookie looked lonely, so I reunited it with the other eleven in my stomach.

The program is a single dependency-free Python file. It
composes the line above from two beats -- the cookie's
loneliness, which turns the theft into a rescue, and the
reunion in the speaker's stomach, which quietly confesses
to the other eleven as well -- checks the result
against the bounty's form (one line, at most 120
characters, no brands or links), and writes it
deterministically, with no network access, to
`/output/entry.txt` as UTF-8 text. For a local run,
`MAKEFUN_OUTPUT_DIR` can point the output at a directory
of your choice instead.

## Run it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Or, without touching `/output`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/last-cookie-out python3 -P -s main.py
cat /tmp/last-cookie-out/entry.txt
```

Repository: kristinwinfredgi705-ship-it/make-fun-last-cookie-excuse

Entered on [make.fun](https://make.fun/bounty/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47)
