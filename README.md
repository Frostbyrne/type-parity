# Type Parity: can you type your language?

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25011751.svg)](https://doi.org/10.5281/zenodo.25011751)

We took the same text in **204 languages** (FLORES-200) and measured how much of each language's own-script text can be typed with the keyboard layouts **built into** each platform, and at what keystroke cost. Then we generated completed layouts for the languages that are left out.

## Findings

Counts are over 197 languages. The 7 languages typed through input methods (Chinese, Cantonese, Japanese, Korean, Amharic, Tigrinya) are reported separately, because keyboard-layout data doesn't model IMEs.

| | Windows | macOS | Linux (XKB) | Android* | ChromeOS* |
|---|---|---|---|---|---|
| No built-in layout labelled for the language | **105** | **124** | 60 | 135 | 162 |
| Can't reach 98% of letters on *any* built-in layout | **18** | 12 | 2 | 64 | 68 |
| Can't reach 99.9% on any built-in layout | 22 | 20 | 9 | 69 | 71 |

\*Android and ChromeOS data are CLDR snapshots from about 2013 to 2018. Both platforms have added many layouts since (e.g. via Gboard), so read those columns as historical.

- **Windows:** 18 languages with roughly **100 million speakers** can't be typed even at 98% on any built-in layout. Typing them means third-party software or character pickers. Most are West African: Ewe, Fon, Akan/Twi, Bambara, Mossi, Kabiyè, Kanuri, Nuer, Dinka. The rest are Kashmiri, Sindhi, Shan, and Malay-world languages in Jawi script (Acehnese, Banjar, Minangkabau). The usual missing characters are `ɔ ɛ ɖ ʋ ɣ ŋ ǝ`, combining tone marks, and extended Arabic letters such as `ڪ ٲ ڬ`.
- **Linux is best, with gaps.** 188 of 197 languages reach 99.9% on some installed layout. But the dedicated Nigerian **Yoruba layout `ng(yoruba)` types only 79.9% of Yoruba letters**: it has ẹ ọ ṣ but no way to enter tone marks (25,526 tone marks in the test text). Users must find an unrelated layout, such as French BÉPO, to type their language.
- **No layout at all.** For 105 languages on Windows and 124 on macOS there is no layout labelled for the language, even where another layout happens to work. A speaker has to know which foreign layout to pick.

Per-language results: `results/<platform>/<code>.json`. Summaries: [results/SUMMARY_cldr.md](results/SUMMARY_cldr.md), [results/SUMMARY_xkb.md](results/SUMMARY_xkb.md).

## The fix: generated layouts

[`tools/genlayout.py`](tools/genlayout.py) completes a layout. It keeps the language's existing layout, or US QWERTY when there is none, and puts each missing letter on AltGr of the key it derives from: `ɛ→e`, `ɔ→o`, `ƙ→k`, `ҡ→к`. Uppercase goes on AltGr+Shift, and combining tone marks go on AltGr + the number row. Only characters seen at least 5 times are added, so corpus noise is ignored. Every layout is verified with the same typing model used for the measurement.

- **Linux:** 35 completed XKB layouts in [`layouts/xkb/`](layouts/xkb). All 35 compile with libxkbcommon and reach ≥ 99.98% letter coverage. Yoruba goes from 0.799 to 1.000 by adding tone marks (AltGr+1 = acute, AltGr+Shift+1 = grave) to `ng(yoruba)`; Nuer from 0.942 to 1.000; Kashmiri from 0.963 to 1.000.
- **Windows:** 14 MSKLC sources in [`layouts/windows/`](layouts/windows) (`.klc`, compile with Microsoft Keyboard Layout Creator) for the Latin-script languages with no complete built-in layout: Akan, Bambara, Dinka, Dyula, Ewe, Fon, Kabiyè, Kanuri, Lombard, Mossi, Nuer, Silesian, Tamasheq and Twi. Each reaches ≥ 99.98% at 1.08 to 1.35 keystrokes per character. Results: [results/generated_klc.json](results/generated_klc.json).

Install an XKB layout: copy the file to `~/.config/xkb/symbols/tp` and select layout `tp`, variant `<code>`, with `setxkbmap` or your desktop's input settings.

## Method

[BENCH.md](BENCH.md).

- **Text:** FLORES-200 devtest, 1,012 sentences per language.
- **What counts:** only characters in the language's own script, plus combining marks. Foreign names in other scripts are ignored, because real users switch layouts.
- **Layout model:** each layout is a set of producible strings with keystroke costs. Modifiers count, deadkeys and Compose sequences count, and Android long-press costs 2. Generic OS escape hatches (Alt+numpad codes, Ctrl+Shift+U) don't count.
- **Typing a text:** a dynamic program over grapheme clusters finds the cheapest way to type it. Marks within a cluster are treated as order-free, which models Unicode canonical reordering.
- **Native layout:** a layout counts as native if its language tag matches (macrolanguage-aware) and its script matches the text.

**Data:**
- Linux: xkeyboard-config 2.48 with libxkbcommon 1.13.2. Compose sequences are included except `<Multi_key>` ones, because most layouts have no Compose key.
- Windows, macOS, Android, ChromeOS: Unicode CLDR release 43, the last release that included platform keyboard data.

**Limitations:**
- Platform snapshots age. macOS input *methods* such as Tamil Anjal aren't in CLDR's macOS data, so macOS Tamil, Lao and Santali show 0 and are not counted as findings.
- Coverage counts characters a layout *can* produce; it says nothing about how comfortable the layout is.
- FLORES Akan uses U+2184 `ↄ` where `ɔ` is meant, which inflates Akan's gap.
- Speaker counts are CLDR estimates.

Companion projects: [SMS Language Tax](https://github.com/Frostbyrne/sms-language-tax), [Search Parity](https://github.com/Frostbyrne/search-parity).

Data: FLORES-200 (CC BY-SA 4.0). CLDR keyboard data (Unicode License). Code and generated layouts: MIT.
