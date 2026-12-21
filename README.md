# makefun-u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9-v4

[![make.fun · u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)
[![rank](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/lightxa/makefun-u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9-v4/rank.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)
[![reward](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/lightxa/makefun-u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9-v4/reward.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)

Santa's Late Delivery Excuse: a one-line entry for the make.fun bounty of the
same name. The program writes exactly this line:

> Sorry I'm late. Your kid caught me on the doorbell cam and negotiated: one extra present, or the footage goes to the class chat.

## Why the line works

Santa is speaking at the door, frazzled and deadpan, so the excuse lands as
something he would actually say rather than a description of him. The setup is
one short apology, then the turn arrives fast: the delay was not weather,
reindeer, or a stuck chimney, but a child who caught him on the doorbell
camera and opened negotiations. "Negotiated" gives the kid all the power and
Santa none, and the ransom is stated plainly, one extra present, before the
final twist names the real threat, the footage reaching the class chat. That
last detail is specific and modern, which keeps the gag fresh, and nothing in
the line explains itself after the punchline.

The stakes stay deliberately small and believable. The child does not ask for
money or threaten the whole North Pole, only one extra present in exchange for
keeping one piece of footage out of one class chat. That proportion is part of
the joke: Santa has been outmanoeuvred not by a grand villain but by a kid
with a camera, a deadline he cannot afford to miss, and a very clear price.

## How to run

Python 3, standard library only, no network and no dependencies:

```sh
python3 main.py
```

That writes the line to `/output/entry.txt`, creating the directory if
needed. For local checks, pass an output path as the first argument:

```sh
python3 main.py /tmp/entry.txt
```

## Verification

Run locally with an explicit output path, then read the file back:

- Output text matches the line quoted above exactly.
- Length is 128 characters and 128 bytes, inside the 1 to 140 character gate.
- The file holds that single line with no trailing newline, so a byte count
  check should expect 128 rather than 129.
- The text is valid UTF-8, a single line, and not only white space.
- `python3 -m py_compile main.py` passes.

These checks cover only the fixed output and that the program compiles. They
do not measure how the line scores with a judge, and no local run can confirm
the bounty result.

## Limits

The entry is deliberately one fixed line: the program takes no input beyond
the optional output path, generates nothing at runtime, and makes no network
calls. Writing to `/output/entry.txt` needs permission to create that
directory, which the bounty sandbox provides; locally, use the argument form
above.
