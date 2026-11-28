# Recovered development history

All snapshots are imported from the actual available calculator files in conversation order; Git commit dates record this import, not historical dates. Each binary has a verified length and checksum, and the source round-trips exactly. Original filenames below distinguish recovered builds.

The GitHub import adds a repository initialization commit and recreates the
ten development commits in order. Commit IDs differ from the local Git bundle;
the calculator binaries and decoded source blobs match it byte for byte.

| # | Original file | Change | File bytes | Program bytes | Commit (GitHub) |
|---|---|---|---:|---:|---|
| 1 | `gokart(2).83p` | Import recovered v83.1 historical baseline | 970 | 896 | `118df3859c37` |
| 2 | `GOKART-unlocked.83p` | Remove program edit protection | 970 | 896 | `fe0536c5396d` |
| 3 | `GOKART2.83p` | Add 50cc and 100cc classes alongside classic 150cc | 2034 | 1960 | `43ff6e3f1c0c` |
| 4 | `GOKART3.83p` | Add score-dependent puns and update copyright (interim v83.3) | 2235 | 2161 | `3fc47f3d1e9c` |
| 5 | `GOKART-v83.2-revised.83p` | Restore v83.2 version and shorten copyright to TITAN | 2214 | 2140 | `92d7f3232369` |
| 6 | `GOKART-v83.2-copyright-fix.83p` | Move copyright below title frame | 2214 | 2140 | `bf1e8633fbf5` |
| 7 | `GOKART.83p` | Restore internal program name GOKART | 2214 | 2140 | `48e504f31f1c` |
| 8 | `centered/GOKART.83p` | Center game-over messages | 2214 | 2140 | `33205dec3625` |
| 9 | `final83/GOKART.83p` | Use mutually exclusive ending branches and classic low-score pun | 2238 | 2164 | `ff7eab982d4e` |
| 10 | `class83/GOKART.83p` | Show selected racing class on results screen | 2305 | 2231 | `90c8a5ea8770` |

## SHA-256

```text
48b37e1bc99bf3c1452a8934de1c20f490d35efd26580766805c9c327c4a9791  gokart(2).83p
c544dc90c161679836883166d3e20f36191a48256bc6296fc0153777abc7d501  GOKART-unlocked.83p
d329e30da550720740aeb34ce722ccc8a4c43877dea0c9daa5c1a69d44f30849  GOKART2.83p
e1eb5494cb8749b71fa6778626788495433f90d36da6b3e829b19361d84fbb4b  GOKART3.83p
f7f32267d6fded7058623f340d2aba3b9f1132d76802d0b10ad3be4896e5ddd4  GOKART-v83.2-revised.83p
122def9137ec37f8323f58b7611b34eddaab50ecc14608aabb9ac1d42f58901e  GOKART-v83.2-copyright-fix.83p
624b46effbddef4cd4d9b7f7d24cda3f9a5764b5f49a29485e757d02619988d1  GOKART.83p
3c9bbf34fe36c5840aa91ee8f67f5cdbe6dce5f3ac7186b2abd03ee1ff83c696  centered/GOKART.83p
61ec7ef5e69645d7f96047df38505aa99aea5edb6d72621c38109913ff04bf27  final83/GOKART.83p
48b57fd2a3705cbe4c79c4bc3265e7fd69671e6bd3aff2739060df5ae7fbb322  class83/GOKART.83p
```
