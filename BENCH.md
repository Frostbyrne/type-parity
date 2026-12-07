# Type Parity protocol (v1): can you type your language?

**Input text:** `data/text/<code>.txt` = FLORES-200 devtest for the language (NFC, 1012 sentences). Language metadata (names, speakers) is in `data/langs_summary.json`.

**Characters that count:** every code point except whitespace and ASCII digits. Report two coverages:
- `cov_all`: over all counted characters, frequency-weighted.
- `cov_letters`: over code points with General_Category L* or M* only. This is the headline metric.

**Layout model:** a layout yields a set of producible strings, each with a keystroke cost:
- A key press costs 1, plus 1 per non-lock modifier held (Shift, AltGr/Option, Ctrl+Alt). Caps-lock layers count as Shift-equivalent.
- A deadkey or compose sequence costs the sum of its parts. Example: deadkey then letter = 2 to 4 keystrokes.
- On touch layouts (Android), a long-press alternative costs 2.
- Characters reachable only through a generic OS feature (Windows Alt+numpad, Linux Ctrl+Shift+U hex input, macOS Character Viewer) are **untypeable** for this benchmark, because ordinary users can't use them.

**Typing a text:** NFD-normalize the text. Then run a dynamic program that covers it with the NFD forms of producible strings at minimum cost. A position no producible string can cover is an *untypeable* character: skip it with a large penalty, count it, and record which characters they were. Report `kpc`, the keystrokes per counted character over the typeable part.

**Which layouts:**
- (a) `native`: layouts labeled for that language, matched by ISO 639 code, macrolanguage-aware via `langcodes`; for example `swh` matches `sw`, `zsm` matches `ms`, `pes` matches `fa`. The best native layout is the one with maximum `cov_letters`, ties broken by lower `kpc`.
- (b) `any`: the best layout on the whole platform for that text, i.e. what a savvy user could install from the built-in list.

**Output:** `results/<platform>/<code>.json` = `{code, platform, native: {layout, cov_letters, cov_all, kpc, untypeable: [[char, count], ...top 15], n_native_layouts}, any: {same fields}}`. When there is no native layout, `native` is `null`. Also write `results/<platform>/LAYOUTS.md` listing the parsed layouts and their language assignments, and `NOTES.md` covering parser caveats.

**Platforms:** `windows`, `osx`, `android`, `chromeos` (CLDR release-43 keyboards, the last release with platform data; snapshots are about 2013–2018), and `linux-xkb` (xkeyboard-config installed at /usr/share/X11/xkb plus the Compose table for en_US.UTF-8). Rules: nice -n 19, one core, never pkill/killall, no commits.
