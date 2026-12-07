# chromeos -- parser notes and sanity checks (CLDR 43)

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

## ChromeOS-specific caveats

- ChromeOS deadkeys output combining marks (e.g. U+0301) and use `transformFailure="omit"`, so the bare mark is only
  producible through transforms such as `U+0301 NBSP -> U+0301`.
- `be-t-k0-chromeos` in this snapshot has no і (U+0456) / ў (U+045E) (Russian-like letters instead): data gap.
- Only 54 layouts, almost all European; no Arabic, Indic or Southeast Asian layouts exist in this platform's data.

## Sanity checks

Direct evaluation of named layouts (`tools/cldr_eval.py --check <platform> <layout> <code>`). `strict` = cov_letters under the strict order-sensitive reading (concatenated NFD must equal text NFD); `full-DP` = the region decomposition agrees with one plain DP over the whole text.

| layout | text | cov_letters | core | cov_all | kpc | strict | full-DP | top untypeable |
|---|---|---|---|---|---|---|---|---|
| en-t-k0-chromeos | eng_Latn | 0.999776 | 0.999935 | 0.999782 | 1.0323 | 0.999776 | OK | á (U+00E1)×7, ö (U+00F6)×2, í (U+00ED)×2, ó (U+00F3)×2, é (U+00E9)×2, ğ (U+011F)×1 |
| fr-t-k0-chromeos | fra_Latn | 0.999890 | 0.999906 | 0.999894 | 1.0341 | 0.999890 | OK | œ (U+0153)×12, ñ (U+00F1)×1, ş (U+015F)×1 |

  French keystroke costs on fr-t-k0-chromeos: é=1, è=1, ê=2, â=2, ë=3, î=2, ô=2, û=2, ç=1, à=1, É=4, Ê=3, œ=untypeable


### Vietnamese, Yoruba, Javanese (from the result JSONs)

| code | native layout | native cov_letters | native kpc | best any | any cov_letters | any kpc |
|---|---|---|---|---|---|---|
| vie_Latn | null | - | - | fi-t-k0-chromeos | 1.000000 | 1.7726 |
| yor_Latn | null | - | - | is-t-k0-chromeos | 1.000000 | 1.5695 |
| jav_Latn | null | - | - | cs-t-k0-chromeos-qwerty | 1.000000 | 1.029 |

### Languages with no native layout (`native: null`): 168 of 204

ace_Arab, ace_Latn, acm_Arab, acq_Arab, aeb_Arab, afr_Latn, ajp_Arab, aka_Latn, als_Latn, amh_Ethi, apc_Arab, arb_Arab, arb_Latn, ars_Arab, ary_Arab, arz_Arab, asm_Beng, ast_Latn, awa_Deva, ayr_Latn, azb_Arab, azj_Latn, bak_Cyrl, bam_Latn, ban_Latn, bem_Latn, ben_Beng, bho_Deva, bjn_Arab, bjn_Latn, bod_Tibt, bos_Latn, bug_Latn, ceb_Latn, cjk_Latn, ckb_Arab, crh_Latn, cym_Latn, dik_Latn, dyu_Latn, dzo_Tibt, epo_Latn, eus_Latn, ewe_Latn, fao_Latn, fij_Latn, fon_Latn, fur_Latn, fuv_Latn, gaz_Latn, gla_Latn, gle_Latn, glg_Latn, grn_Latn, guj_Gujr, hat_Latn, hau_Latn, hin_Deva, hne_Deva, ibo_Latn, ilo_Latn, ind_Latn, jav_Latn, kab_Latn, kac_Latn, kam_Latn, kan_Knda, kas_Arab, kas_Deva, kaz_Cyrl, kbp_Latn, kea_Latn, khm_Khmr, kik_Latn, kin_Latn, kir_Cyrl, kmb_Latn, kmr_Latn, knc_Arab, knc_Latn, kon_Latn, kor_Hang, lao_Laoo, lij_Latn, lim_Latn, lin_Latn, lmo_Latn, ltz_Latn, lua_Latn, lug_Latn, luo_Latn, lus_Latn, mag_Deva, mai_Deva, mal_Mlym, mar_Deva, min_Arab, min_Latn, mkd_Cyrl, mlt_Latn, mni_Beng, mos_Latn, mri_Latn, mya_Mymr, nno_Latn, npi_Deva, nso_Latn, nus_Latn, nya_Latn, oci_Latn, ory_Orya, pag_Latn, pan_Guru, pap_Latn, pbt_Arab, pes_Arab, plt_Latn, prs_Arab, quy_Latn, run_Latn, sag_Latn, san_Deva, sat_Olck, scn_Latn, shn_Mymr, sin_Sinh, smo_Latn, sna_Latn, snd_Arab, som_Latn, sot_Latn, srd_Latn, ssw_Latn, sun_Latn, swh_Latn, szl_Latn, tam_Taml, taq_Latn, taq_Tfng, tat_Cyrl, tel_Telu, tgk_Cyrl, tgl_Latn, tha_Thai, tir_Ethi, tpi_Latn, tsn_Latn, tso_Latn, tuk_Latn, tum_Latn, twi_Latn, tzm_Tfng, uig_Arab, umb_Latn, urd_Arab, uzn_Latn, vec_Latn, vie_Latn, war_Latn, wol_Latn, xho_Latn, ydd_Hebr, yor_Latn, yue_Hant, zho_Hans, zho_Hant, zsm_Latn, zul_Latn

Example: uzn_Latn (Northern Uzbek) has `native: null`; best any = en-CA-t-k0-chromeos (cov_letters 1.0000).
