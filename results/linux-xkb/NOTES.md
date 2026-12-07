# linux-xkb: parser notes and caveats

Code: `tools/xkb_eval.py` (run with `nice -n 19 taskset -c 7 .venv-xkb/bin/python tools/xkb_eval.py`).
Data: xkeyboard-config 2.48 (`/usr/share/X11/xkb`), libxkbcommon 1.13.2,
`/usr/share/X11/locale/en_US.UTF-8/Compose`. Python deps (venv `.venv-xkb`): `langcodes`, `regex`.

## Layout extraction
- The layouts are every `<layout>` and `<variant>` in `rules/evdev.xml`: 597 compiled, and 1 (`custom`) failed
  because it is a placeholder with no symbols file. `evdev.extras.xml` (the "exotic" layouts that GNOME shows only
  with `show-all-sources`) is **not** included.
- Each layout is compiled through libxkbcommon via ctypes with `rules=evdev, model=pc105, options=""`, single group.
  For every key and shift level the evaluator reads the keysyms with `xkb_keymap_key_get_syms_by_level`, and the
  modifier masks that select that level with `xkb_keymap_key_get_mods_for_level`.
- **Only physical pc105 keys count**: the alphanumeric block (`TLDE`, `AE01-12`, `AD01-12`, `AC01-12`, `AB01-10`,
  `BKSL`, `LSGT`, `SPCE`) plus the keypad. The virtual keycodes `<LVL3>` and `<MDSW>` and the `<Ixxx>` media keys are
  ignored. This matters because `<LVL3>` always carries `ISO_Level3_Shift`, even on layouts like plain `us` where no
  physical key reaches level 3. Likewise `<I443>` carries `EuroSign` on every keymap.
- **Reachable modifiers**: each physical key (main block plus Shift, Caps, Ctrl, Alt, Win and Menu) is pressed alone in
  a fresh `xkb_state`, and the resulting effective modifiers are recorded. A level counts only when one of its masks
  uses reachable modifiers alone. So level 3 counts only when some physical key (usually RAlt) is
  `ISO_Level3_Shift`, and level 5 only when some key gives `LevelFive`.
- **Cost** = 1 + the number of modifier bits in the cheapest mask. Shift, AltGr, Level5 and Ctrl/Alt count 1 each,
  and so does Lock: caps-lock layers count as Shift-equivalent, as BENCH requires. NumLock-dependent keypad levels are
  costed the same way.
- Keysyms become text through `xkb_keysym_to_utf8`. Control characters (BackSpace, Tab, Return and so on) are dropped.
  When one level carries several keysyms, they are all treated as producible at that cost.

## Dead keys and Compose
- Keysyms named `dead_*` produce nothing on their own. They are resolved through the Compose file, which is parsed
  directly; keysym names are resolved with `xkb_keysym_from_name`. A sequence is producible if it starts with a dead
  key and every keysym in it is reachable on the layout. Its cost is the sum of the costs of its keys, so for
  example `dead_acute` (AltGr+key) followed by `e` costs 2+1 = 3.
- **`<Multi_key>` sequences are excluded**: 3589 of them. Most layouts have no Compose key by default; it
  needs an XKB option such as `compose:ralt`, which ordinary users don't set. 1556 non-Multi_key sequences remain.
- The en_US Compose file also has 15 one-keysym "sequences": Khmer `U17fb..U17ff`, Arabic lam-alef ligature keysyms,
  `<ch>` and others. On layouts that carry those keysyms, they replace the keysym's own output with the
  multi-character string.
- Dead-key chains (dead key, dead key, letter) are included where Compose lists them. A dead key followed by a key
  that has no Compose entry produces nothing; libxkbcommon and GTK both cancel the sequence.
- `Ctrl+Shift+U` hex input (GTK/IBus) is treated as untypeable, as BENCH requires.

## Language assignment
- Languages come from `<languageList><iso639Id>` in evdev.xml. A variant without its own list inherits its layout's
  list, following the libxkbregistry convention.
- Matching is macrolanguage-aware: both sides are normalized with `langcodes.standardize_tag(x, macro=True)` and reduced
  to the language subtag. They match if they are equal, or if one side is the IANA macrolanguage of the other
  (`langcodes.data_dicts.MACROLANGUAGES`). Examples: `swa` matches `swh`; `msa` matches `zsm`; `fas` matches `pes`;
  `kur` matches `kmr` and `ckb`; `ara` matches `arb`, `ary`, `arz` and other Arabic varieties. Two siblings under one
  macrolanguage do **not** match each other, so `ary` layouts aren't native for `arb`. One exception: `prs` (Dari)
  normalizes to `fa-AF`, so `fa` layouts are native for both `pes_Arab` and `prs_Arab`. `hbs` is special-cased to `sh`,
  so `hbs` layouts are native for `hrv`, `srp` and `bos`.
- Matching is by language only, not script. A language with several FLORES scripts (`ace`, `bjn`, `min`, `kas`, `knc`,
  `taq`) gets the same native layout list for each script, and the best one is picked by coverage. Some evdev labels
  are generous: `in(ben)` and `in(ori)` are labelled `sat`, which makes them "native" for `sat_Olck`, and the base
  `in` layout lists about 70 Indic languages.
- `und`, `zxx` and `mul` never match.
- **Script-aware native filter.** A language-matched layout counts as native only if (a) more than 50% of its cheap
  single-letter outputs (cost <= 2) are in the FLORES script (Script_Extensions), or (b) it reaches
  `cov_letters >= 0.5` on the text. For example, `id(javanese)` (Javanese script, tagged `jav`) is excluded for
  `jav_Latn`. Excluded layouts are listed per language in the JSON field `native_excluded_by_script`, and
  `n_native_layouts` counts only the layouts that remain.

## Counting rules
This is BENCH v1 plus the coordinator corrections.
- The text is NFD-normalized and split on whitespace (whitespace is never typed). Each token is covered by a
  minimum-cost DP over the NFD forms of producible strings. An uncovered position is skipped with penalty 10^6 and
  recorded. Unique tokens are solved once and weighted by their frequency.
- **Grapheme clusters and mark order.** Concatenating the NFD forms of typed pieces is not NFD of the result,
  because canonical ordering sorts combining marks by ccc. For example, typing `ô` then a combining dot below gives
  `o U+0302 U+0323`, which is canonically equivalent to `ộ`. So besides exact NFD substring matches, the DP has a
  cluster transition: a base b followed by the mark multiset M can be typed by one producible string p (base b,
  marks(p) ⊆ M as multisets) plus mark-only producible strings covering the rest of M. The cheapest such cover is
  found by a small DP over sub-multisets. Marks no piece covers are reported as untypeable, while the rest of the
  cluster still counts as typed. **Approximation:** mark order is ignored entirely, including for marks with ccc=0
  (e.g. Indic or Thai vowel signs), where order is significant. A typing order that is not canonically equivalent
  could therefore be accepted. In practice this matters little, because those marks are typed one key each anyway.
- **Script restriction**, classified per occurrence:
  - *own*: the character's Script_Extensions include the language's script (Latn→Latn, Hans/Hant→Hani,
    Jpan→Hani|Hira|Kana, Hang→Hang, and the ISO 15924 suffix otherwise). An Inherited combining mark (gc M*,
    sc=Zinh) is own **only when attached to an own-script base**. Without this rule, accents in Latin names inside Lao
    or Thai text would count against the layout.
  - *common*: Script=Common characters (punctuation, symbols). They count in `cov_all` only when the layout typed
    them, so they can never be untypeable.
  - Everything else is ignored: foreign-script letters, marks on foreign bases, ZWJ/ZWNJ (sc=Zinh but gc Cf),
    whitespace and ASCII digits. Native digits of the script (e.g. Myanmar or Shan digits) are own-script and count in
    `cov_all`.
- `cov_letters` counts own occurrences with gc L*/M*. `cov_all` counts own occurrences plus typed Common
  occurrences. `cov_letters_core` is `cov_letters` restricted to characters that occur at least 5 times in the
  language's text.
- `kpc` is the sum of the costs of the DP segments that contain at least one in-scope (own or common) character,
  divided by the number of typed in-scope occurrences. Coverage and kpc are both per **NFD code point**. A precomposed
  letter typed with one key, such as `é` on `fr`, therefore costs 1 for 2 code points, i.e. kpc 0.5 per code point.
  A missing precomposed letter appears in `untypeable` as its missing combining mark (e.g. U+0301), not as the
  letter.
- The best layout has maximal `cov_letters`, with ties broken by lower `kpc`. Ties beyond that go to the first
  candidate in the bound-sorted order. The search is exact but pruned: layouts are visited in order of an upper bound
  on `cov_letters`, and the DP is skipped when the bound or a kpc lower bound can't beat the incumbent.
- **IME languages** (`zho_Hans`, `zho_Hant`, `yue_Hant`, `jpn_Jpan`, `kor_Hang`, `amh_Ethi`, `tir_Ethi`) carry
  `"ime_required": true`, and SUMMARY_xkb.md leaves them out of its counts. On Linux these languages are typed with
  IBus or Fcitx (pinyin, anthy/mozc, hangul, m17n Ethiopic), which XKB does not model. The xkb `kr` layouts are
  US QWERTY plus Hangul/Hanja toggle keys and produce no jamo. They fail the script filter, so `kor_Hang` has no native
  layout. `jp(kana)` covers kana only (Han is untypeable), and `et` covers only the bare Ethiopic consonants.

## Output files
- `<code>.json` follows the BENCH schema plus `ime_required` (top level) and `cov_letters_core` in each block.
- `LAYOUTS.md` lists each layout with its iso639 list, the FLORES codes it matched, its producible-string count and
  its number of dead keys.
- `_meta.txt` is JSON despite its extension, kept so it doesn't match `*.json` globs. It holds the sanity-check
  results and Compose counts that `--summary` reads.

## Corpus observations
- `aka_Latn` and `twi_Latn` use U+2184/U+2183 (LATIN SMALL/CAPITAL REVERSED C) in places where `ɔ`/`Ɔ` is meant.
  No layout produces these characters, so they cap coverage (aka 0.994). This is corpus noise, not a layout gap.
- `fr(afnor)`, `fr(bepo*)`, `fr(bre)`, `cz`, `hu` and `ie(UnicodeExpert)` often win "any" for Latin-script languages
  that have no native layout. They carry many dead keys (dead_belowdot, dead_hook, dead_stroke and others).

## Known limitations
- Only one group, the layout itself, is modeled. Real users usually add `us` as a second group; that is outside the
  protocol, and the script restriction makes it mostly irrelevant.
- The modifier cost counts held modifiers. It does not distinguish latch or lock keys (`ISO_Level3_Latch`,
  `ISO_Level5_Lock`) from held ones.
- `xkb_keymap_key_get_mods_for_level` includes masks with Lock, so a Caps-Lock layer (cost 2) is considered alongside
  Shift (cost 2); they cost the same, so the result is unaffected.
- The m17n/IBus "Other" input methods are out of scope. Those are how many Indic and African languages are actually
  typed on Linux.
