# osx -- parser notes and sanity checks (CLDR 43)

## Model summary (what the parser does)

- **Files**: every `*.xml` in `data/cldr43/keyboards/{platform}/` except `_platform.xml`. The sibling `und/` directory
  (30 files: ccp-IN, dz, kgp, lt, pcm, ug, yrl, yrl-BR) is outside the four platforms and is not evaluated.
- **keyMap / modifiers**: each space-separated alternative is a `+`-joined list; `?` tokens are optional and dropped.
  Cost of a key = 1 + modifiers: Shift (shift/shiftL/shiftR) 1, Caps 1 (caps-lock layers are Shift-equivalent per BENCH),
  AltGr/Option (altR, opt, optL, optR) 1, Windows `ctrl+alt` (AltGr emulation) 1 as a unit, ctrl+altR / ctrl+opt 2.
  Alternatives requiring `cmd`, bare `ctrl` (no Alt) or bare left `alt` are shortcuts/control codes and are dropped; a
  keyMap with no usable alternative is skipped (counts in LAYOUTS.md). The cheapest alternative of a keyMap and the
  cheapest keyMap producing a string win.
- **Fallback**: `settings fallback="omit"` / non-omit fallback only re-produces base-layer strings at a higher cost, so
  it cannot change the cheapest producible set; it is not modelled further. No `import`, `flicks`, `multitap`,
  `layer`, `vkeys`, `reorders`, `backspaces`, `transforms type="final"` or transform `before`/`after` contexts occur in
  the CLDR 43 data for these platforms (the parser records an issue in LAYOUTS.md if it ever meets one).
- **Escapes**: `\u{XXXX}` (also several space-separated hex values) in `to`, `from`, `longPress`. A literal backslash
  is literal (e.g. Yoruba's `\` deadkey).
- **longPress** (Android only in this data): each space-separated item costs 2 + the keyMap's modifier cost.
- **transforms type="simple"** (deadkeys/compose): the cost of `to` is the cheapest decomposition of `from` into
  key outputs that participate in transforms (keys with `transform="no"` are excluded), with up to two further rounds
  allowing outputs of other transforms as components. A key output that is a proper prefix of some `from` is a
  *deadkey* and is NOT itself producible when the layout says failures are omitted (`transformFailure="omit"`,
  ChromeOS) or when the layout spells its literal as `<dk><space>` / `<dk><NBSP>` (Windows/macOS convention; the
  literal then costs dk+space through that transform). Otherwise (e.g. macOS Hindi nukta that only starts a
  `<nukta><virama>` transform) the key output stays producible on its own.
- **Display artefact**: a leading U+25CC DOTTED CIRCLE followed by a combining mark (Android Hindi vowel-sign keys
  `\u25CC\u093E`) is dropped; the key types the mark only.
- **Language assignment**: locale = filename before `-t-k0`, standardised with `langcodes`. Layout script = explicit
  script subtag; else the non-Latin script actually typed by the unmodified layer (from Unicode character names);
  else the likely-subtags script. A layout is *native* for a FLORES text if its language equals the text's
  language or the text language's ISO 639 macrolanguage (langcodes `MACROLANGUAGES`, e.g. swh->sw, zsm->ms, pes->fa,
  arz/acm/...->ar, pbt->ps, min/bjn->ms, ltg->lv) AND either its script matches the FLORES script (Kore=Hang,
  Hans/Hant/Jpan kept distinct) or it types >= 50% of the text's own-script letters. Interpretation note: the
  coordinator's rule "script subtag or likely script matches" is applied with the observed base-layer script
  overriding likely-subtags when the base layer types a non-Latin script; otherwise jv-t-k0-windows (Javanese
  script, likely-subtags says Latn) would still count as native for jav_Latn.

## Counting and DP

- Text: `data/text/<code>.txt` (NFC). The counting unit is a code point of the NFC text. Whitespace and ASCII digits
  never count. Only characters whose Script_Extensions include the FLORES script (Hans/Hant->Han,
  Jpan->Han|Hiragana|Katakana, Hang->Hangul) count, plus Script=Inherited characters (combining marks, ZWJ/ZWNJ);
  Script=Common characters count toward `cov_all` only if the platform's base layout (`en-t-k0-<platform>`) types them;
  everything else (other-script words, Common symbols the base layout lacks) is ignored. `cov_letters` = counted
  characters with gc L*/M*; `cov_letters_core` = same, ignoring characters that occur < 5 times in the text.
  Each JSON has a `counting` block (base layout, counts, top ignored characters).
- DP: the text is NFD-normalised (owners of each NFD code point tracked through canonical reordering) and split into
  grapheme clusters = one ccc=0 code point + following ccc>0 marks (a cluster never splits an input character, so
  e.g. Bengali two-part vowels stay together). A cluster costs the minimum of (a) an exact left-to-right cover by NFD
  producible strings and (b) for base + >=2 marks, an order-free cover: one producible string with that base whose
  marks are a sub-multiset of the cluster's marks plus mark-only producible strings covering the rest (as multisets).
  (b) fixes the canonical-ordering problem (typing o+U+0302 then U+0323 gives NFD o U+0323 U+0302 = ộ).
  **Approximation**: marks are treated as an order-free multiset; Unicode only reorders marks of different non-zero
  ccc, and identical-ccc marks keep their typed order, so a typed order that differs among equal-ccc marks is
  (wrongly) accepted. Strings spanning several clusters (e.g. Indic conjunct keys) are used by an exact DP over
  cluster boundaries in the regions where they match; such strings must match the text literally and end on a
  cluster boundary.
- Untypeable positions are skipped with penalty 1000 each; an input character is untypeable if any of its NFD code
  points is skipped. `kpc` = keystrokes / typeable counted characters (keystrokes for clusters whose characters are
  all untypeable are not counted).
- Best layout = max `cov_letters`, ties by lower `kpc`. `any.n_native_layouts` repeats the native count.
- `ime_required: true` for zho_Hans, zho_Hant, yue_Hant, jpn_Jpan, kor_Hang, amh_Ethi, tir_Ethi: CLDR keyboard data
  has no IME (ja/ko/zh layouts here type Latin; Ethiopic needs syllable composition). Numbers are computed but
  excluded from SUMMARY counts.
- Pre-composed vs decomposed: producible strings are compared in NFD, so a key typing U+00E9 matches text e+U+0301.
- Things ignored: key repeat/hold timing, auto-correct/predictive text on Android, OS-level compose features, layout
  switching cost (the `any` metric assumes the user installs the single best layout).

## macOS-specific caveats

- macOS deadkey states appear in CLDR as placeholder characters (e.g. `Ř` on lt-osx) followed by transforms; the
  deadkey rule above (literal only via `<dk><space>`) keeps such placeholders from counting as typeable letters.
- `ckb-t-k0-osx` lacks U+06D5 ە and U+06A9 ک in this snapshot (Central Kurdish native cov is low); `fa` works better.
- `ms-t-k0-osx` is "Jawi-QWERTY" (Arabic script): native for Arabic-script Malay-macrolanguage texts (bjn_Arab, min_Arab).
- Option layers are AltGr-equivalent (cost 1); Cmd layers are dropped.

## Sanity checks

Direct evaluation of named layouts (`tools/cldr_eval.py --check <platform> <layout> <code>`). `strict` = cov_letters under the strict order-sensitive reading (concatenated NFD must equal text NFD); `full-DP` = the region decomposition agrees with one plain DP over the whole text.

| layout | text | cov_letters | core | cov_all | kpc | strict | full-DP | top untypeable |
|---|---|---|---|---|---|---|---|---|
| en-t-k0-osx | eng_Latn | 0.999953 | 1.000000 | 0.999955 | 1.0334 | 0.999953 | OK | ğ (U+011F)×1, ł (U+0142)×1, ş (U+015F)×1, ă (U+0103)×1, İ (U+0130)×1 |
| fr-t-k0-osx | fra_Latn | 0.999969 | 1.000000 | 0.999970 | 1.0416 | 0.999969 | OK | ğ (U+011F)×1, ł (U+0142)×1, ş (U+015F)×1, ă (U+0103)×1 |

  French keystroke costs on fr-t-k0-osx: é=1, è=1, ê=2, â=2, ë=2, î=2, ô=2, û=2, ç=1, à=1, É=2, Ê=3, œ=2

| vi-t-k0-osx | vie_Latn | 0.999990 | 1.000000 | 0.999046 | 1.2441 | 0.999990 | OK | ” (U+201D)×44, “ (U+201C)×42, ’ (U+2019)×6, ‘ (U+2018)×5, – (U+2013)×3, — (U+2014)×2 |
| hi-t-k0-osx | hin_Deva | 1.000000 | 1.000000 | 0.998463 | 1.098 | 1.000000 | OK | “ (U+201C)×76, ” (U+201D)×76, ¥ (U+00A5)×3, — (U+2014)×2, ‍ (U+200D)×2, ° (U+00B0)×1 |

### Vietnamese, Yoruba, Javanese (from the result JSONs)

| code | native layout | native cov_letters | native kpc | best any | any cov_letters | any kpc |
|---|---|---|---|---|---|---|
| vie_Latn | vi-t-k0-osx | 0.999990 | 1.2441 | se-t-k0-osx | 1.000000 | 1.7908 |
| yor_Latn | null | - | - | fi-t-k0-osx-extended | 1.000000 | 1.5714 |
| jav_Latn | null | - | - | ga-t-k0-osx-extended | 1.000000 | 1.0313 |

### Languages with no native layout (`native: null`): 131 of 204

ace_Arab, ace_Latn, afr_Latn, aka_Latn, als_Latn, amh_Ethi, arb_Latn, asm_Beng, ast_Latn, awa_Deva, ayr_Latn, azb_Arab, bak_Cyrl, bam_Latn, ban_Latn, bem_Latn, bho_Deva, bjn_Latn, bos_Latn, bug_Latn, cat_Latn, ceb_Latn, cjk_Latn, crh_Latn, dik_Latn, dyu_Latn, dzo_Tibt, epo_Latn, eus_Latn, ewe_Latn, fij_Latn, fon_Latn, fur_Latn, fuv_Latn, gaz_Latn, gla_Latn, glg_Latn, grn_Latn, hat_Latn, hau_Latn, hne_Deva, ibo_Latn, ilo_Latn, ind_Latn, jav_Latn, jpn_Jpan, kab_Latn, kac_Latn, kam_Latn, kas_Arab, kas_Deva, kbp_Latn, kea_Latn, khk_Cyrl, kik_Latn, kin_Latn, kir_Cyrl, kmb_Latn, kmr_Latn, knc_Arab, knc_Latn, kon_Latn, kor_Hang, lao_Laoo, lij_Latn, lim_Latn, lin_Latn, lmo_Latn, ltz_Latn, lua_Latn, lug_Latn, luo_Latn, lus_Latn, mag_Deva, mai_Deva, mar_Deva, min_Latn, mni_Beng, mos_Latn, nno_Latn, nso_Latn, nus_Latn, nya_Latn, oci_Latn, pag_Latn, pap_Latn, plt_Latn, quy_Latn, run_Latn, sag_Latn, san_Deva, sat_Olck, scn_Latn, shn_Mymr, smo_Latn, sna_Latn, snd_Arab, som_Latn, sot_Latn, srd_Latn, ssw_Latn, sun_Latn, swh_Latn, szl_Latn, tam_Taml, taq_Latn, taq_Tfng, tat_Cyrl, tgk_Cyrl, tgl_Latn, tir_Ethi, tpi_Latn, tsn_Latn, tso_Latn, tuk_Latn, tum_Latn, twi_Latn, tzm_Tfng, umb_Latn, uzn_Latn, vec_Latn, war_Latn, wol_Latn, xho_Latn, ydd_Hebr, yor_Latn, yue_Hant, zho_Hans, zho_Hant, zsm_Latn, zul_Latn

Example: uzn_Latn (Northern Uzbek) has `native: null`; best any = chr-t-k0-osx-qwerty (cov_letters 1.0000).
