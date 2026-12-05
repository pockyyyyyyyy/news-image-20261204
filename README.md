# Friday 4 December 2026 on one page

[![news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/pockyyyyyyyy/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/pockyyyyyyyy/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

Friday 4 December 2026 on one page: 38 dated, sourced stories across 12 regions and 17 fields, 12 drawn scenes, a map and a date check

## Summary

One 1024×1024 flat-vector infographic summing up world news first reported on Friday 4 December 2026. Every story on the page was first reported that day — anything from 3 December or earlier was left out and is listed in the red DATE CHECK box instead. The page carries a count strip, a six-number stat strip, a region distribution bar, a seven-event UTC timeline, 12 illustrated story cards (each with a verification badge and a named source), a numbered world map, a 26-item "ALSO ON FRIDAY 4 DECEMBER" list, a DATE CHECK box, and a footer legend explaining the badges. All scenes are drawn geometric illustrations, not photographs.

## Run it

```sh
python3 draw_page.py        # renders entry.png (1024x1024, deterministic)
MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` (Node, standard library only) validates `entry.png` — PNG signature, IHDR 1024×1024, size ≤ 1 MiB, zero-length IEND chunk — then copies it to `$MAKEFUN_OUTPUT_DIR` (default `/output`) with mode 0644 and verifies the copied size matches.

## The image

### The 12 big stories

| # | Story | Source | Badge |
|---|-------|--------|-------|
| 1 | US jobs shock: payrolls fall 6,000 | Reuters / BLS | OFFICIAL |
| 2 | AI rout: Nvidia sinks 7.8% | WSJ / AP / Reuters | CONFIRMED |
| 3 | Russian missiles hit Kyiv again | Reuters | CONFIRMED |
| 4 | Blast at Russia's nuclear centre kills 5 | BBC / Reuters | CONFIRMED |
| 5 | Three tankers hit mines in Hormuz | Reuters (IRGC claim) | CLAIM |
| 6 | EU sends €1.79bn to Ukraine | European Commission | OFFICIAL |
| 7 | India hikes rates 50bp to 6% | Reuters / RBI | OFFICIAL |
| 8 | Yoon's sentence cut to 23 years | Reuters / Yonhap | CONFIRMED |
| 9 | Volcano erupts, ash 10 km high | Tokyo VAAC / KVERT | OFFICIAL |
| 10 | Hostages seized at Pakistan mine | Reuters | REPORTED |
| 11 | Mercosur at a "red line" | Reuters | CONFIRMED |
| 12 | 23 migrants drown off Tunisia | Reuters / AFP | CONFIRMED |

### ALSO ON FRIDAY 4 DECEMBER — 26 more stories

13. Bolton gets 6 months, $2.25m fine (AP) · 14. Italy strike hits ~70,000 flyers (The Local) · 15. Trump breaks ground on TSMC Arizona (Reuters) · 16. Paris: ~40 states target shadow fleet (AP) · 17. Netanyahu accepts Oct 7 inquiry (Times of Israel) · 18. Hezbollah "Friday of Anger" in Beirut (DW) · 19. Duterte testifies at impeachment trial (ABS-CBN) · 20. Abby Choi: three life sentences (Reuters) · 21. NZ coalition talks stall (Stuff / RNZ) · 22. Leaflet plane over Havana; jets scrambled (AP) · 23. OECD lifts 2026 growth to 3.2% (Reuters) · 24. Chutkan blocks Trump Arlington arch (AP) · 25. Johnson wins MN recount, 260th seat (AP) · 26. IMO talks end with no carbon deal (Reuters) · 27. Crypto market value below $2tn (Reuters) · 28. EU may probe Anthropic, OpenAI (Bloomberg) · 29. Iran hackers threaten US jails (Reuters) · 30. IDF kills six gunmen in S. Syria (IDF) · 31. US blockade cost Iran $33bn+ (CENTCOM) · 32. Pezeshkian: Iran open to US talks (Hindustan Times) · 33. Gaza sites declared disaster areas (WAFA) · 34. Saudi intercepts Riyadh missile (Drop Site) · 35. Houthi attacks displaced 429,000+ (Asharq) · 36. IED kills 9 travellers in Borno (CDA News) · 37. Ladakh polls: 71.85% turnout (The Hindu) · 38. Bologna 1–0 Roma, first Roma defeat (Flashscore)

### DATE CHECK — left out as other days' news

Huang hearing 3 Dec · Bitcoin low $50,910 3 Dec · Gaza force 500 3 Dec · Kyiv mall strike 3 Dec · Trump 63 pardons 3 Dec · Permitting law 3 Dec · Lutnick subpoena 3 Dec · DoorDash breach 3 Dec · Houthi navy chief strike 3 Dec · 918 drones 3 Dec · Hakimi award 2 Dec · France poverty 2 Dec · Nepal toll 5,366 3 Dec · France–Haiti vote 3 Dec · Thaksin acquittal 2 Dec · Bougainville vote 2 Dec · WMO El Niño 3 Dec · Spurs–Fulham 3 Dec · Kim China visit 1 Dec · Epstein vote 2 Dec

## Verification

```sh
python3 draw_page.py
sha256sum entry.png   # run twice: identical hash
MAKEFUN_OUTPUT_DIR=out1 node main.ts
MAKEFUN_OUTPUT_DIR=out2 node main.ts
sha256sum entry.png out1/entry.png out2/entry.png   # all three identical
```

Measured results:

- `entry.png`: 1024×1024, 300,465 bytes (under the 1,048,576-byte limit)
- sha256: `c5eb46be9ed509c19a7bf4778cb8ac181eaa6d4030e01d1b94ce36c818aa0e1a`
- `draw_page.py` run twice: byte-identical output (same sha256)
- `main.ts` run twice (`out1`, `out2`): all three files share the same sha256
- No text truncations in the render (the draw script prints `truncations: NONE`); a few long lines were fitted by shrinking the font one or two steps (e.g. card 4's title to 20px, card 5/10 bodies to 12px, the DATE CHECK items to 8px) instead of cutting words
- 300px-wide thumbnail checked: headline, all 12 card titles and the big numbers stay readable; no text overflows its card or overlaps another element
- 10-item self-check: count strip ✓ · big-number strip ✓ · region bar ✓ · UTC timeline ✓ · 12 cards ✓ · numbered map ✓ · ALSO list with 26 items ✓ · DATE CHECK box ✓ · footer legend ✓ · badges + named sources on every card ✓
- Story total: 38 (12 cards + 26 list items), every one first reported Friday 4 December 2026 per the research file
