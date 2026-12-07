# android -- parser notes and sanity checks (CLDR 43)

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

## Android-specific caveats

- The CLDR 43 Android snapshots are often incomplete phone layouts: `hi-t-k0-android*` has no shift layer
  (independent vowels and aspirated consonants such as ए श थ अ are missing), `nb-t-k0-android*` lacks å/ø/æ,
  `fa-t-k0-android*` types Arabic yeh U+064A instead of Farsi yeh U+06CC, `ka-t-k0-android*` lacks several letters.
  Low Android scores often reflect these data gaps rather than the real Gboard/AOSP keyboards.
- The `opt` keyMap is the symbols layer; switching to it is modelled like a modifier (+1). Long-press = 2.
- `-600dpi` / `-768dpi` tablet variants are separate layouts (near duplicates).
- Android files have no transforms; accents come from long-press lists.

## Sanity checks

Direct evaluation of named layouts (`tools/cldr_eval.py --check <platform> <layout> <code>`). `strict` = cov_letters under the strict order-sensitive reading (concatenated NFD must equal text NFD); `full-DP` = the region decomposition agrees with one plain DP over the whole text.

| layout | text | cov_letters | core | cov_all | kpc | strict | full-DP | top untypeable |
|---|---|---|---|---|---|---|---|---|
| en-t-k0-android | eng_Latn | 0.999953 | 1.000000 | 0.999955 | 1.0366 | 0.999953 | OK | ğ (U+011F)×1, ł (U+0142)×1, ş (U+015F)×1, ă (U+0103)×1, İ (U+0130)×1 |
| fr-t-k0-android | fra_Latn | 0.999961 | 1.000000 | 0.999962 | 1.0675 | 0.999961 | OK | ğ (U+011F)×1, ł (U+0142)×1, ñ (U+00F1)×1, ş (U+015F)×1, ă (U+0103)×1 |

  French keystroke costs on fr-t-k0-android: é=2, è=2, ê=2, â=2, ë=2, î=2, ô=2, û=2, ç=2, à=2, É=3, Ê=3, œ=2

| vi-t-k0-android | vie_Latn | 0.999933 | 1.000000 | 0.999935 | 1.313 | 0.999933 | OK | ö (U+00F6)×2, ğ (U+011F)×1, Ü (U+00DC)×1, ü (U+00FC)×1, ñ (U+00F1)×1, ş (U+015F)×1 |
| hi-t-k0-android | hin_Deva | 0.899482 | 0.899499 | 0.898769 | 1.0065 | 0.899482 | OK | ए (U+090F)×1036, श (U+0936)×911, अ (U+0905)×863, थ (U+0925)×727, औ (U+0914)×629, भ (U+092D)×627 |

### Vietnamese, Yoruba, Javanese (from the result JSONs)

| code | native layout | native cov_letters | native kpc | best any | any cov_letters | any kpc |
|---|---|---|---|---|---|---|
| vie_Latn | vi-t-k0-android-600dpi | 0.999933 | 1.3127 | vi-t-k0-android-600dpi | 0.999933 | 1.3127 |
| yor_Latn | null | - | - | vi-t-k0-android-600dpi | 0.943374 | 1.334 |
| jav_Latn | null | - | - | eo-t-k0-android-600dpi | 1.000000 | 1.0661 |

### Languages with no native layout (`native: null`): 142 of 204

ace_Arab, ace_Latn, aka_Latn, als_Latn, amh_Ethi, arb_Latn, asm_Beng, ast_Latn, awa_Deva, ayr_Latn, azb_Arab, azj_Latn, bak_Cyrl, bam_Latn, ban_Latn, bem_Latn, ben_Beng, bho_Deva, bjn_Arab, bod_Tibt, bos_Latn, bug_Latn, ceb_Latn, cjk_Latn, ckb_Arab, crh_Latn, cym_Latn, dik_Latn, dyu_Latn, dzo_Tibt, eus_Latn, ewe_Latn, fao_Latn, fij_Latn, fon_Latn, fur_Latn, fuv_Latn, gaz_Latn, gla_Latn, gle_Latn, glg_Latn, grn_Latn, guj_Gujr, hat_Latn, hau_Latn, hne_Deva, ibo_Latn, ilo_Latn, jav_Latn, jpn_Jpan, kab_Latn, kac_Latn, kam_Latn, kan_Knda, kas_Arab, kas_Deva, kaz_Cyrl, kbp_Latn, kea_Latn, kik_Latn, kin_Latn, kmb_Latn, kmr_Latn, knc_Arab, knc_Latn, kon_Latn, kor_Hang, lij_Latn, lim_Latn, lin_Latn, lmo_Latn, ltz_Latn, lua_Latn, lug_Latn, luo_Latn, lus_Latn, mag_Deva, mai_Deva, mal_Mlym, mar_Deva, min_Arab, mlt_Latn, mni_Beng, mos_Latn, mri_Latn, mya_Mymr, nno_Latn, npi_Deva, nso_Latn, nus_Latn, nya_Latn, oci_Latn, ory_Orya, pag_Latn, pan_Guru, pap_Latn, pbt_Arab, plt_Latn, quy_Latn, run_Latn, sag_Latn, san_Deva, sat_Olck, scn_Latn, shn_Mymr, sin_Sinh, smo_Latn, sna_Latn, snd_Arab, som_Latn, sot_Latn, srd_Latn, ssw_Latn, sun_Latn, szl_Latn, tam_Taml, taq_Latn, taq_Tfng, tat_Cyrl, tel_Telu, tgk_Cyrl, tir_Ethi, tpi_Latn, tsn_Latn, tso_Latn, tuk_Latn, tum_Latn, twi_Latn, tzm_Tfng, uig_Arab, umb_Latn, urd_Arab, uzn_Latn, vec_Latn, war_Latn, wol_Latn, xho_Latn, ydd_Hebr, yor_Latn, yue_Hant, zho_Hans, zho_Hant

Example: uzn_Latn (Northern Uzbek) has `native: null`; best any = fr-t-k0-android-768dpi (cov_letters 1.0000).
