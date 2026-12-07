# windows -- parser notes and sanity checks (CLDR 43)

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

## Windows-specific caveats

- `srb-t-k0-windows` (Sora) contains Georgian code points (U+10Dx) where Sora Sompeng (U+110Dx) is expected: a
  CLDR data error; its observed script is reported as Geor. Not relevant to any FLORES text.
- `hy-AREVMDA` standardises to `hyw` (Western Armenian), so it is not native for hye_Armn.
- `ja`, `ko`, `zh*` layouts are the IME front ends and type only Latin; their languages are IME languages.
- `uz-t-k0-windows` is "Uzbek Cyrillic" (no native layout for uzn_Latn); the N'Ko layouts (bm, dyu, man) and
  Buginese/Javanese-script layouts are not native for the Latin-script FLORES texts.
- US English has no deadkeys, so accented letters in foreign names in eng_Latn are genuinely untypeable.

## Sanity checks

Direct evaluation of named layouts (`tools/cldr_eval.py --check <platform> <layout> <code>`). `strict` = cov_letters under the strict order-sensitive reading (concatenated NFD must equal text NFD); `full-DP` = the region decomposition agrees with one plain DP over the whole text.

| layout | text | cov_letters | core | cov_all | kpc | strict | full-DP | top untypeable |
|---|---|---|---|---|---|---|---|---|
| en-t-k0-windows | eng_Latn | 0.999776 | 0.999935 | 0.999782 | 1.0323 | 0.999776 | OK | á (U+00E1)×7, ö (U+00F6)×2, í (U+00ED)×2, ó (U+00F3)×2, é (U+00E9)×2, ğ (U+011F)×1 |
| fr-t-k0-windows | fra_Latn | 0.999530 | 0.999616 | 0.999544 | 1.0331 | 0.999530 | OK | É (U+00C9)×37, œ (U+0153)×12, á (U+00E1)×2, í (U+00ED)×2, ó (U+00F3)×2, ğ (U+011F)×1 |

  French keystroke costs on fr-t-k0-windows: é=1, è=1, ê=2, â=2, ë=3, î=2, ô=2, û=2, ç=1, à=1, É=untypeable, Ê=3, œ=untypeable

| vi-t-k0-windows | vie_Latn | 0.999943 | 1.000000 | 0.999944 | 1.244 | 0.977677 | OK | ö (U+00F6)×2, ğ (U+011F)×1, Ü (U+00DC)×1, ü (U+00FC)×1, ş (U+015F)×1 |
| yo-t-k0-windows | yor_Latn | 0.999397 | 0.999479 | 0.999413 | 1.2798 | 0.999377 | OK | ◌̀ (U+0300)×20, ◌́ (U+0301)×14, ę (U+0119)×11, ḿ (U+1E3F)×5, ạ (U+1EA1)×1, Ü (U+00DC)×1 |
| hi-t-k0-windows | hin_Deva | 1.000000 | 1.000000 | 0.998946 | 1.0964 | 1.000000 | OK | : (U+003A)×34, \| (U+007C)×20, ; (U+003B)×16, ' (U+0027)×14, / (U+002F)×9, ? (U+003F)×6 |
| hi-t-k0-windows-legacy | hin_Deva | 1.000000 | 1.000000 | 0.999981 | 1.098 | 1.000000 | OK | ‍ (U+200D)×2 |

### Vietnamese, Yoruba, Javanese (from the result JSONs)

| code | native layout | native cov_letters | native kpc | best any | any cov_letters | any kpc |
|---|---|---|---|---|---|---|
| vie_Latn | vi-t-k0-windows | 0.999943 | 1.244 | vi-t-k0-windows | 0.999943 | 1.244 |
| yor_Latn | yo-t-k0-windows | 0.999397 | 1.2798 | en-IN-t-k0-windows | 0.999847 | 2.054 |
| jav_Latn | null | - | - | cs-t-k0-windows | 0.999991 | 1.0289 |

### Languages with no native layout (`native: null`): 107 of 204

ace_Arab, ace_Latn, afr_Latn, aka_Latn, amh_Ethi, arb_Latn, ast_Latn, awa_Deva, ayr_Latn, azb_Arab, bam_Latn, ban_Latn, bem_Latn, bho_Deva, bjn_Arab, bjn_Latn, bos_Latn, bug_Latn, cat_Latn, ceb_Latn, cjk_Latn, crh_Latn, cym_Latn, dik_Latn, dyu_Latn, epo_Latn, eus_Latn, ewe_Latn, fij_Latn, fon_Latn, fur_Latn, fuv_Latn, gaz_Latn, glg_Latn, hat_Latn, hne_Deva, hrv_Latn, ilo_Latn, ind_Latn, jav_Latn, kab_Latn, kac_Latn, kam_Latn, kas_Arab, kas_Deva, kbp_Latn, kea_Latn, kik_Latn, kin_Latn, kmb_Latn, kmr_Latn, knc_Arab, knc_Latn, kon_Latn, lij_Latn, lim_Latn, lin_Latn, lmo_Latn, lua_Latn, lug_Latn, luo_Latn, lus_Latn, mag_Deva, mai_Deva, min_Arab, min_Latn, mni_Beng, mos_Latn, nno_Latn, nus_Latn, nya_Latn, oci_Latn, pag_Latn, pap_Latn, plt_Latn, quy_Latn, run_Latn, sag_Latn, san_Deva, scn_Latn, shn_Mymr, smo_Latn, sna_Latn, snd_Arab, som_Latn, sot_Latn, srd_Latn, ssw_Latn, sun_Latn, swh_Latn, szl_Latn, taq_Latn, tgl_Latn, tir_Ethi, tpi_Latn, tso_Latn, tum_Latn, twi_Latn, tzm_Tfng, umb_Latn, uzn_Latn, vec_Latn, war_Latn, xho_Latn, ydd_Hebr, zsm_Latn, zul_Latn

Example: uzn_Latn (Northern Uzbek) has `native: null`; best any = bg-Latn-t-k0-windows (cov_letters 1.0000).
