# tiny-checkers-engine

Engine checkers 8x8 (English draughts) dalam satu file Python ≤ 4 KB, buat lomba make.fun tiny-checkers-01.

## Cara main

Engine bicara ke env lewat `MAKEFUN_ENV_URL`: `POST /game`, `POST /move`, sampai status `done`.

## Mesin

- Bitboard Python int, move-gen capture multi-jump lengkap (capture wajib, lompat lanjut, crown menghentikan langkah).
- Alpha-beta + iterative deepening dengan budget node tetap per langkah (deterministik, tanpa jam).
- Quiescence: daun selalu diperpanjang lewat capture yang tersedia.
- Transposition table + ordering capture dulu.
- Eval: material (man 100, king ~150–220 skala endgame) + piece-square (advance, tengah, back-rank guard, king sentral) + bonus trade saat unggul material.

## Lomba

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/0xarihunter/Tiny-checkers-engine/rank.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/0xarihunter/Tiny-checkers-engine/reward.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)

Catatan: nama repo di badge mengikuti nama repo saat Ari membuatnya; kalau namanya berubah, badge diperbaiki sebelum submit.

## Lisensi

MIT — lihat LICENSE.
