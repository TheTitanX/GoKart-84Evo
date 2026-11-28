# GoKart v83.2 (TI-83)

A tiny scrolling racing game written in TI-BASIC by Mike Brunner (Titan_X).
Originally developed in 1998, archived on ticalc.org in January 2000, and
revisited in November 2026. The ambulance is still in service!

## Play

Download [`GOKART.83p`](GOKART.83p) and transfer it to an original monochrome
TI-83 using compatible link software, or import it into Wabbitemu with your own
TI-83 ROM. Press `PRGM`, select `GOKART` from `EXEC`, and press `ENTER` to run.
The program is unlocked. Importing it replaces an existing program of the same name.

- Left/right arrows: steer between the road boundaries.
- `2nd`: pause; `ENTER`: resume.
- Earn 10 points per loop; advance a stage each 1,000 points.

| Class | Kart row | Additional delay per loop |
| --- | ---: | ---: |
| 50cc | 4 | 30 iterations |
| 100cc | 5 | 15 iterations |
| 150cc | 6 | None (classic gameplay) |

The game-over screen includes the score, stage, selected class and a score-based
message. See [player README](docs/readme.txt) and [changelog](CHANGELOG.md).

## Development

The full recovered development sequence is represented by ten Git commits,
followed by a documentation/packaging commit. These are reconstructed snapshots,
not the original historical commit records. The archive listing calls the old
release v83.0; the recovered binary and its README display v83.1.

- `GOKART.83p`: current calculator binary (original TI-83 format).
- `src/GOKART.tibasic`: decoded, byte-round-trippable TI-BASIC source.
- `tools/gokart_codec.py`: Python 3 codec for the token subset used in GoKart.
- `docs/original-readme.txt`: recovered original documentation, unmodified.
- `docs/development-history.md`: snapshot provenance and checksums.
- `docs/testing.md`: manual regression checklist.
- `release/gokart83.zip`: calculator distribution ZIP.

Verify the source/binary correspondence (standard-library Python only):

```sh
python tools/gokart_codec.py verify GOKART.83p src/GOKART.tibasic
```

After editing the source, rebuild to a separate file:

```sh
python tools/gokart_codec.py build GOKART.83p src/GOKART.tibasic build.83p
```

The codec retains the template's header, variable name and protection flag,
recalculates lengths and checksum, and only supports GoKart's known token subset.
Do not strip spaces or replace glyphs indiscriminately: text inside strings is
significant, and `ᵀ`, `⁻` and `b` encode specific TI tokens. Colons and newlines
retain the original separators. See the [TI-83 token reference](https://debrouxl.github.io/tilp-linkguide/ti83/tokens.html).

## Compatibility and status

The original and first difficulty build were reported working in Wabbitemu.
The recovered files have valid checksums and byte-exact source round trips.
The final snapshot has not been independently executed in this environment.
TI-83 Plus/TI-84 Plus require format conversion; CE/Evo ports are not included.
The TI-86 version is a separate project. No calculator ROMs are distributed.

Original archive: [ticalc.org, file 10721](https://www.ticalc.org/archives/files/fileinfo/107/10721.html).

Copyright (C) 1998-2026 TITAN / Mike Brunner. No new software license has
been assigned; licensing terms remain for the author to decide.
