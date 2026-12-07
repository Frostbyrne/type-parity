# Outreach log

## Drafted (needs an account the owner controls; not filed)

### xkeyboard-config: `ng(yoruba)` has no tone marks
* **Target:** https://gitlab.freedesktop.org/xkeyboard-config/xkeyboard-config/-/issues (freedesktop GitLab account required)
* **Title:** ng(yoruba): no way to type Yoruba tone marks (acute/grave), only 80% of Yoruba text typeable
* **Body:** The `ng(yoruba)` variant (xkeyboard-config 2.48) provides ẹ ọ ṣ but no acute or grave tone input: no dead keys and no combining marks. Standard Yoruba orthography marks tone on most syllables. On the FLORES-200 Yoruba devtest text, 25,526 of about 127k letters are tone marks (U+0301/U+0300), so only 79.9% of the text can be typed with this layout. Today users have to switch to unrelated layouts such as fr(bepo_afnor). Suggested fix: add U+0301 and U+0300 (and U+0304 for the occasional macron) as combining characters or dead keys on level 3/4, e.g. AltGr+1 / AltGr+Shift+1. A tested symbols file that reaches 100% is at https://github.com/Frostbyrne/type-parity/blob/main/layouts/xkb/yor_Latn.xkb (method in the repo's BENCH.md).

### Unicode CLDR keyboard repository (3.0)
* **Target:** https://github.com/unicode-org/cldr (keyboards/3.0 PRs require the Unicode CLA)
* Contribute LDML 3.0 layouts for the 14 Latin-script languages with no complete built-in Windows layout (sources: `layouts/windows/*.klc`; conversion needed).
