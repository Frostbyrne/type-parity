# linux-xkb summary

Platform `linux-xkb`: 597 xkeyboard-config layouts+variants (evdev.xml, xkeyboard-config 2.48, libxkbcommon 1.13.2), dead keys resolved via the en_US.UTF-8 Compose table (1556 non-Multi_key sequences kept, 3589 Multi_key sequences excluded). Protocol: BENCH.md v1 plus the coordinator corrections: only the language's own script (Script_Extensions) and inherited combining marks count; Script=Common characters count in `cov_all` only where typed; IME languages reported separately.

Counts below are over the 197 non-IME languages (204 total minus 7 IME languages).

| measure | languages |
|---|---|
| have >=1 native layout (ISO 639 match in evdev.xml) | 137 / 197 |
| no native layout | 60 |
| native cov_letters >= 0.999 | 123 |
| native cov_letters >= 0.98 | 135 |
| native cov_letters < 0.9 | 1 |
| native cov_letters_core >= 0.999 (chars seen >= 5 times) | 123 |
| best "any" layout cov_letters >= 0.999 | 188 / 197 |
| best "any" layout cov_letters < 0.98 (cannot reach 0.98 on any layout) | 2 / 197 |

Coverage is over NFD code points (see linux-xkb/NOTES.md), so a missing precomposed letter shows up as its missing combining mark.

## Worst languages (best "any" layout)

| code | name | native layout | native cov_L | any layout | any cov_L | cov_L core | kpc | top untypeable (any) |
|---|---|---|---|---|---|---|---|---|
| nus_Latn | Nuer | - | - | gh(gillbt) | 0.942436 | 0.942429 | 1.1218 | `̈` U+0308×6766 |
| kas_Arab | Kashmiri (Arabic) | - | - | pk(pak_urdu_phonetic) | 0.963018 | 0.963053 | 1.1647 | `ٲ` U+0672×1001 `ٛ` U+065B×988 `ۍ` U+06CD×779 `ٚ` U+065A×673 `ۄ` U+06C4×278 `٠` U+0660×18 `ٮ` U+066E×6 `ٿ` U+067F×5 |
| knc_Latn | Central Kanuri (Latin) | - | - | cm(mmuock) | 0.983541 | 0.98354 | 1.1275 | `ə` U+0259×1863 |
| taq_Latn | Tamasheq (Latin) | - | - | dz(azerty-deadkeys) | 0.983853 | 0.983871 | 1.128 | `ǝ` U+01DD×1661 `ə` U+0259×11 `Ǝ` U+018E×1 `ɔ` U+0254×1 `̧` U+0327×1 |
| bjn_Arab | Banjar (Arabic) | id(melayu-phoneticx) | 0.98987 | id(melayu-phoneticx) | 0.98987 | 0.989879 | 1.0866 | `ڬ` U+06AC×904 `ۑ` U+06D1×61 `ݞ` U+075E×51 `ۜ` U+06DC×1 |
| min_Arab | Minangkabau (Arabic) | id(melayu-phoneticx) | 0.990132 | id(melayu-phoneticx) | 0.990132 | 0.990151 | 1.0781 | `ڬ` U+06AC×1016 `̇` U+0307×1 `ﮎ` U+FB8E×1 |
| aka_Latn | Akan | gh(akan) | 0.993828 | ml(us-intl) | 0.993998 | 0.993997 | 1.1266 | `ↄ` U+2184×593 `Ↄ` U+2183×10 |
| dik_Latn | Southwestern Dinka | - | - | ml(fr-oss) | 0.997002 | 0.997012 | 1.1857 | `ɣ` U+0263×266 `Ɣ` U+0194×10 `̇` U+0307×1 |
| fon_Latn | Fon | tg | 0.998801 | tg | 0.998801 | 0.998947 | 1.2473 | `̆` U+0306×100 `́` U+0301×6 `̣` U+0323×5 `Ð` U+00D0×3 `̧` U+0327×3 `̇` U+0307×2 `̌` U+030C×2 `̰` U+0330×2 |
| twi_Latn | Twi | gh(akan) | 0.999206 | ml(us-intl) | 0.999357 | 0.999367 | 1.1285 | `ↄ` U+2184×63 `ł` U+0142×1 |
| taq_Tfng | Tamasheq (Tifinagh) | - | - | dz(ber) | 0.999374 | 0.999374 | 1.1293 | `̣` U+0323×47 `̌` U+030C×9 |
| kbp_Latn | Kabiyè | tg | 0.999526 | tg | 0.999526 | 0.999587 | 1.3505 | `Đ` U+0110×41 `ɑ` U+0251×6 `ɭ` U+026D×3 `̂` U+0302×2 `ł` U+0142×1 `ʈ` U+0288×1 |
| ewe_Latn | Ewe | tg | 0.999642 | tg | 0.999642 | 0.999682 | 1.1464 | `̆` U+0306×27 `Đ` U+0110×5 `ƞ` U+019E×1 `̇` U+0307×1 `̧` U+0327×1 `ᴐ` U+1D10×1 |
| ace_Arab | Acehnese (Arabic) | id(melayu-phoneticx) | 0.999758 | id(melayu-phoneticx) | 0.999758 | 0.999758 | 1.1145 | `⹁` U+2E41×130 `۰` U+06F0×61 `۲` U+06F2×31 `ڬ` U+06AC×21 `۸` U+06F8×13 `۹` U+06F9×9 `۳` U+06F3×8 `⁏` U+204F×2 |
| snd_Arab | Sindhi | pk(snd) | 0.999762 | pk(snd) | 0.999762 | 0.999773 | 1.0769 | `ی` U+06CC×21 `ں` U+06BA×1 |
| knc_Arab | Central Kanuri (Arabic) | - | - | pk(pak_urdu_phonetic) | 0.999875 | 0.999875 | 1.3962 | `٠` U+0660×25 `١` U+0661×14 `ڤ` U+06A4×12 `٢` U+0662×6 `٩` U+0669×6 `٥` U+0665×5 `٧` U+0667×5 `٤` U+0664×4 |
| ckb_Arab | Central Kurdish | iq(ku_ara) | 0.999907 | iq(ku_ara) | 0.999907 | 0.999907 | 1.0635 | `ھ` U+06BE×10 |
| asm_Beng | Assamese | in(asm-kagapa) | 0.999944 | in(ben_baishakhi) | 0.999944 | 0.999944 | 1.2481 | `৷` U+09F7×99 `ʼ` U+02BC×6 |
| fuv_Latn | Nigerian Fulfulde | gh(fula) | 0.987761 | cm(qwerty) | 0.999969 | 1.0 | 1.0588 | `ı` U+0131×2 `̆` U+0306×1 |
| mos_Latn | Mossi | - | - | tg | 0.99997 | 1.0 | 1.1126 | `̆` U+0306×2 `̧` U+0327×1 |
| grn_Latn | Guarani | - | - | br(nativo-us) | 0.999974 | 1.0 | 1.0446 | `ʼ` U+02BC×3 |
| bak_Cyrl | Bashkir | ru(bak) | 0.999982 | ru(bak) | 0.999982 | 1.0 | 1.0151 | `І` U+0406×2 |
| hau_Latn | Hausa | gh(hausa) | 0.994891 | ie(UnicodeExpert) | 0.999991 | 1.0 | 1.0435 | `ƴ` U+01B4×1 |
| arb_Latn | Standard Arabic (Latin) | - | - | sk | 0.999992 | 1.0 | 1.0226 | `ُ` U+064F×1 |
| tgk_Cyrl | Tajik | tj(legacy) | 0.999992 | tj(legacy) | 0.999992 | 0.999992 | 1.0752 | `̆` U+0306×1 |
| mya_Mymr | Burmese | mm | 0.999993 | mm | 0.999993 | 1.0 | 1.1359 | `ၤ` U+1064×1 |
| ace_Latn | Acehnese (Latin) | id | 0.981273 | ch | 1.0 | 1.0 | 1.0233 | - |
| acm_Arab | Mesopotamian Arabic | ara(azerty) | 1.0 | ara(azerty) | 1.0 | 1.0 | 1.0087 | - |
| acq_Arab | Ta'izzi-Adeni Arabic | ara(azerty) | 1.0 | ara(azerty) | 1.0 | 1.0 | 1.0121 | - |
| aeb_Arab | Tunisian Arabic | ara(azerty) | 1.0 | ara(azerty) | 1.0 | 1.0 | 1.0143 | - |

## Worst native layouts

| code | name | native layout | cov_L | cov_L core | cov_all | top untypeable |
|---|---|---|---|---|---|---|
| yor_Latn | Yoruba | ng(yoruba) | 0.799137 | 0.799168 | 0.803184 | `́` U+0301×13433 `̀` U+0300×12093 `̨` U+0328×11 `̈` U+0308×4 `̣` U+0323×2 `̂` U+0302×1 |
| bug_Latn | Buginese | id | 0.971394 | 0.971444 | 0.972572 | `́` U+0301×2932 `̀` U+0300×440 `̈` U+0308×2 `̃` U+0303×1 `̄` U+0304×1 `̆` U+0306×1 |
| ace_Latn | Acehnese (Latin) | id | 0.981273 | 0.981297 | 0.981745 | `̈` U+0308×954 `̂` U+0302×546 `́` U+0301×448 `̀` U+0300×290 `ł` U+0142×1 `̃` U+0303×1 |
| wol_Latn | Wolof | sn | 0.987521 | 0.98754 | 0.987865 | `̈` U+0308×1286 `̂` U+0302×9 `̆` U+0306×1 `̧` U+0327×1 |
| fuv_Latn | Nigerian Fulfulde | gh(fula) | 0.987761 | 0.987821 | 0.988093 | `ɓ` U+0253×1149 `Ɓ` U+0181×24 `́` U+0301×7 `ŋ` U+014B×3 `̀` U+0300×2 `̆` U+0306×1 |
| sun_Latn | Sundanese | id | 0.9881 | 0.988143 | 0.988401 | `́` U+0301×1369 `̆` U+0306×2 `̀` U+0300×1 `̈` U+0308×1 `̧` U+0327×1 |
| bjn_Arab | Banjar (Arabic) | id(melayu-phoneticx) | 0.98987 | 0.989879 | 0.990246 | `ڬ` U+06AC×904 `ۑ` U+06D1×61 `ݞ` U+075E×51 `ۜ` U+06DC×1 |
| min_Arab | Minangkabau (Arabic) | id(melayu-phoneticx) | 0.990132 | 0.990151 | 0.990503 | `ڬ` U+06AC×1016 `̇` U+0307×1 `ﮎ` U+FB8E×1 |
| bam_Latn | Bambara | ml | 0.991316 | 0.991315 | 0.991582 | `̃` U+0303×881 |
| aka_Latn | Akan | gh(akan) | 0.993828 | 0.993898 | 0.994003 | `ↄ` U+2184×593 `́` U+0301×10 `Ↄ` U+2183×10 `̈` U+0308×3 `̆` U+0306×2 `̇` U+0307×1 |
| hau_Latn | Hausa | gh(hausa) | 0.994891 | 0.994917 | 0.99502 | `ƙ` U+0199×465 `ɓ` U+0253×72 `Ƙ` U+0198×21 `́` U+0301×10 `Ɓ` U+0181×1 `̆` U+0306×1 |
| ban_Latn | Balinese | id | 0.99712 | 0.997169 | 0.99719 | `́` U+0301×347 `̈` U+0308×3 `̆` U+0306×2 `̧` U+0327×1 |
| ibo_Latn | Igbo | ng(igbo) | 0.998133 | 0.998218 | 0.9982 | `̀` U+0300×161 `́` U+0301×36 `̄` U+0304×13 `̈` U+0308×4 `̃` U+0303×3 `ł` U+0142×1 |
| fon_Latn | Fon | tg | 0.998801 | 0.998947 | 0.998827 | `̆` U+0306×100 `́` U+0301×6 `̣` U+0323×5 `Ð` U+00D0×3 `̧` U+0327×3 `̇` U+0307×2 |
| twi_Latn | Twi | gh(akan) | 0.999206 | 0.999287 | 0.999227 | `ↄ` U+2184×63 `́` U+0301×8 `̈` U+0308×4 `̆` U+0306×2 `ł` U+0142×1 `̧` U+0327×1 |
| kbp_Latn | Kabiyè | tg | 0.999526 | 0.999587 | 0.999542 | `Đ` U+0110×41 `ɑ` U+0251×6 `ɭ` U+026D×3 `̂` U+0302×2 `ł` U+0142×1 `ʈ` U+0288×1 |
| ind_Latn | Indonesian | id | 0.999589 | 0.999631 | 0.9996 | `̂` U+0302×20 `̃` U+0303×19 `̈` U+0308×5 `̊` U+030A×2 `º` U+00BA×1 `œ` U+0153×1 |
| ewe_Latn | Ewe | tg | 0.999642 | 0.999682 | 0.99965 | `̆` U+0306×27 `Đ` U+0110×5 `ƞ` U+019E×1 `̇` U+0307×1 `̧` U+0327×1 `ᴐ` U+1D10×1 |
| ace_Arab | Acehnese (Arabic) | id(melayu-phoneticx) | 0.999758 | 0.999758 | 0.996973 | `⹁` U+2E41×130 `۰` U+06F0×61 `۲` U+06F2×31 `ڬ` U+06AC×21 `۸` U+06F8×13 `۹` U+06F9×9 |
| snd_Arab | Sindhi | pk(snd) | 0.999762 | 0.999773 | 0.999771 | `ی` U+06CC×21 `ں` U+06BA×1 |
| jav_Latn | Javanese | id | 0.999798 | 0.999868 | 0.999803 | `́` U+0301×15 `̈` U+0308×4 `̆` U+0306×2 `̃` U+0303×1 `̧` U+0327×1 |
| min_Latn | Minangkabau (Latin) | id | 0.999821 | 0.999906 | 0.999826 | `́` U+0301×11 `̈` U+0308×4 `̆` U+0306×2 `ł` U+0142×1 `̃` U+0303×1 `̇` U+0307×1 |
| zsm_Latn | Standard Malay | id | 0.999838 | 0.999911 | 0.999841 | `́` U+0301×11 `̈` U+0308×4 `̆` U+0306×2 `ł` U+0142×1 `̃` U+0303×1 `̧` U+0327×1 |
| bjn_Latn | Banjar (Latin) | id | 0.999853 | 0.999922 | 0.999857 | `́` U+0301×9 `̈` U+0308×4 `̃` U+0303×1 `̆` U+0306×1 `̇` U+0307×1 `̧` U+0327×1 |
| azj_Latn | North Azerbaijani | az | 0.999883 | 0.99993 | 0.999886 | `W` U+0057×9 `w` U+0077×4 `́` U+0301×2 |
| ckb_Arab | Central Kurdish | iq(ku_ara) | 0.999907 | 0.999907 | 0.99991 | `ھ` U+06BE×10 |
| asm_Beng | Assamese | in(asm-kagapa) | 0.999944 | 0.999944 | 0.999048 | `৷` U+09F7×99 `ʼ` U+02BC×6 |
| pag_Latn | Pangasinan | ph | 0.999953 | 1.0 | 0.999954 | `̆` U+0306×2 `̈` U+0308×2 `ł` U+0142×1 |
| ceb_Latn | Cebuano | ph | 0.999954 | 1.0 | 0.999955 | `̈` U+0308×4 `̆` U+0306×2 |
| tgl_Latn | Filipino | ph | 0.999956 | 1.0 | 0.999957 | `̈` U+0308×4 `ƒ` U+0192×1 `̊` U+030A×1 |

## Languages with no native layout

| code | name | best any layout | cov_L | kpc | top untypeable |
|---|---|---|---|---|---|
| nus_Latn | Nuer | gh(gillbt) | 0.942436 | 1.1218 | `̈` U+0308×6766 |
| kas_Arab | Kashmiri (Arabic) | pk(pak_urdu_phonetic) | 0.963018 | 1.1647 | `ٲ` U+0672×1001 `ٛ` U+065B×988 `ۍ` U+06CD×779 `ٚ` U+065A×673 `ۄ` U+06C4×278 |
| knc_Latn | Central Kanuri (Latin) | cm(mmuock) | 0.983541 | 1.1275 | `ə` U+0259×1863 |
| taq_Latn | Tamasheq (Latin) | dz(azerty-deadkeys) | 0.983853 | 1.128 | `ǝ` U+01DD×1661 `ə` U+0259×11 `Ǝ` U+018E×1 `ɔ` U+0254×1 `̧` U+0327×1 |
| dik_Latn | Southwestern Dinka | ml(fr-oss) | 0.997002 | 1.1857 | `ɣ` U+0263×266 `Ɣ` U+0194×10 `̇` U+0307×1 |
| taq_Tfng | Tamasheq (Tifinagh) | dz(ber) | 0.999374 | 1.1293 | `̣` U+0323×47 `̌` U+030C×9 |
| knc_Arab | Central Kanuri (Arabic) | pk(pak_urdu_phonetic) | 0.999875 | 1.3962 | `٠` U+0660×25 `١` U+0661×14 `ڤ` U+06A4×12 `٢` U+0662×6 `٩` U+0669×6 |
| mos_Latn | Mossi | tg | 0.99997 | 1.1126 | `̆` U+0306×2 `̧` U+0327×1 |
| grn_Latn | Guarani | br(nativo-us) | 0.999974 | 1.0446 | `ʼ` U+02BC×3 |
| arb_Latn | Standard Arabic (Latin) | sk | 0.999992 | 1.0226 | `ُ` U+064F×1 |
| afr_Latn | Afrikaans | fr(afnor) | 1.0 | 1.0294 | - |
| ayr_Latn | Central Aymara | fi(classic) | 1.0 | 1.0203 | - |
| bem_Latn | Bemba | fr(afnor) | 1.0 | 1.0248 | - |
| cjk_Latn | Chokwe | cz | 1.0 | 1.0233 | - |
| cym_Latn | Welsh | fr(bepo_latin9) | 1.0 | 1.0291 | - |
| dyu_Latn | Dyula | ml(fr-oss) | 1.0 | 0.9982 | - |
| eus_Latn | Basque | cz | 1.0 | 1.0236 | - |
| fij_Latn | Fijian | fr(bepo) | 1.0 | 1.0272 | - |
| gaz_Latn | West Central Oromo | fr(bre) | 1.0 | 1.0174 | - |
| glg_Latn | Galician | hu | 1.0 | 1.0047 | - |
| hat_Latn | Haitian Creole | fr(bepo_latin9) | 1.0 | 1.0137 | - |
| kac_Latn | Kachin | fr(bre) | 1.0 | 1.018 | - |
| kam_Latn | Kamba | ke(kik) | 1.0 | 0.9871 | - |
| kas_Deva | Kashmiri (Devanagari) | in | 1.0 | 1.1143 | - |
| kea_Latn | Kabuverdianu | sk | 1.0 | 1.0139 | - |
| kin_Latn | Kinyarwanda | fr(afnor) | 1.0 | 1.0251 | - |
| kmb_Latn | Kimbundu | es(dvorak) | 1.0 | 1.0285 | - |
| kon_Latn | Kongo | fr(bepo) | 1.0 | 1.0243 | - |
| lij_Latn | Ligurian | fr(afnor) | 1.0 | 1.0372 | - |
| lim_Latn | Limburgish | fr(afnor) | 1.0 | 1.0267 | - |
| lin_Latn | Lingala | fr(bepo_latin9) | 1.0 | 1.0238 | - |
| lmo_Latn | Lombard | fr(afnor) | 1.0 | 1.0177 | - |
| ltz_Latn | Luxembourgish | cz | 1.0 | 1.0534 | - |
| lua_Latn | Luba-Lulua | fr(bepo_latin9) | 1.0 | 1.0249 | - |
| lug_Latn | Ganda | fr(afnor) | 1.0 | 1.0241 | - |
| luo_Latn | Luo (Kenya and Tanzania) | fr(afnor) | 1.0 | 1.0287 | - |
| lus_Latn | Mizo | fr(bepo) | 1.0 | 1.0259 | - |
| mni_Beng | Manipuri | in(ben_baishakhi) | 1.0 | 1.162 | - |
| nso_Latn | Northern Sotho | cz | 1.0 | 0.9977 | - |
| nya_Latn | Nyanja | fr(afnor) | 1.0 | 1.0255 | - |
| pap_Latn | Papiamento | hu | 1.0 | 1.0251 | - |
| plt_Latn | Plateau Malagasy | fr(afnor) | 1.0 | 1.0224 | - |
| quy_Latn | Ayacucho Quechua | es(dvorak) | 1.0 | 1.0185 | - |
| run_Latn | Rundi | fr(afnor) | 1.0 | 1.0261 | - |
| sag_Latn | Sango | ch(fr) | 1.0 | 1.0128 | - |
| smo_Latn | Samoan | fr(afnor) | 1.0 | 1.0359 | - |
| sna_Latn | Shona | fr(bre) | 1.0 | 1.0106 | - |
| som_Latn | Somali | fr(bre) | 1.0 | 1.0227 | - |
| sot_Latn | Southern Sotho | fr(afnor) | 1.0 | 1.0269 | - |
| srd_Latn | Sardinian | fr(afnor) | 1.0 | 1.0191 | - |
| ssw_Latn | Swati | fr(bre) | 1.0 | 1.0224 | - |
| tpi_Latn | Tok Pisin | fr(bepo) | 1.0 | 1.0245 | - |
| tso_Latn | Tsonga | fr(afnor) | 1.0 | 1.0258 | - |
| tum_Latn | Tumbuka | fr(bepo) | 1.0 | 1.0211 | - |
| tzm_Tfng | Central Atlas Tamazight | ma(tifinagh-extended) | 1.0 | 1.0372 | - |
| umb_Latn | Umbundu | pl(szl) | 1.0 | 1.0333 | - |
| vec_Latn | Venetian | it(scn) | 1.0 | 1.0458 | - |
| xho_Latn | Xhosa | fr(bepo) | 1.0 | 1.0279 | - |
| ydd_Hebr | Eastern Yiddish | il(biblical) | 1.0 | 1.0 | - |
| zul_Latn | Zulu | fr(afnor) | 1.0 | 1.0262 | - |

## IME languages (excluded from the counts above)

Linux users type these through IBus/Fcitx input methods, which XKB data does not model; the XKB-only numbers are shown for completeness.

| code | name | native layout | native cov_L | any layout | any cov_L | top untypeable (native or any) |
|---|---|---|---|---|---|---|
| amh_Ethi | Amharic | et | 0.282138 | et | 0.282138 | `ን` U+1295×3481 `ት` U+1275×2222 `ው` U+12CD×2032 `ስ` U+1235×1788 `ር` U+122D×1765 |
| jpn_Jpan | Japanese | jp(kana) | 0.137469 | jp(kana) | 0.137469 | `゙` U+3099×3982 `の` U+306E×2193 `て` U+3066×2130 `に` U+306B×1461 `は` U+306F×1392 |
| kor_Hang | Korean | - | - | ara(buckwalter) | 0.0 | `ᄋ` U+110B×10741 `ᅡ` U+1161×9392 `ᅵ` U+1175×7602 `ᆫ` U+11AB×6789 `ᅳ` U+1173×6663 |
| tir_Ethi | Tigrinya | - | - | et | 0.17306 | `ን` U+1295×3754 `ብ` U+1265×2997 `ም` U+121D×2994 `ት` U+1275×2838 `ይ` U+12ED×2421 |
| yue_Hant | Cantonese | - | - | fr(afnor) | 0.000704 | `的` U+7684×1440 `。` U+3002×1139 `在` U+5728×461 `一` U+4E00×394 `是` U+662F×367 |
| zho_Hans | Chinese (Simplified) | - | - | fr(afnor) | 0.000679 | `的` U+7684×1490 `。` U+3002×1153 `在` U+5728×445 `是` U+662F×420 `一` U+4E00×392 |
| zho_Hant | Chinese (Traditional) | - | - | fr(afnor) | 0.000608 | `的` U+7684×1451 `。` U+3002×1116 `在` U+5728×417 `是` U+662F×358 `有` U+6709×342 |

## Sanity checks (fixed layout)

| text | layout | cov_letters | cov_core | cov_all | kpc | top untypeable |
|---|---|---|---|---|---|---|
| eng_Latn | us | 0.999776 | 0.999869 | 0.999782 | 1.0323 | `́` U+0301×14 `̈` U+0308×4 `̆` U+0306×2 `ł` U+0142×1 `̃` U+0303×1 `̇` U+0307×1 |
| fra_Latn | fr | 0.999894 | 0.999902 | 0.999898 | 1.0043 | `œ` U+0153×12 `̃` U+0303×1 `̧` U+0327×1 |
| vie_Latn | vn | 0.999958 | 0.999993 | 0.999959 | 0.9158 | `̈` U+0308×4 `̆` U+0306×1 `̧` U+0327×1 |
| yor_Latn | ng(yoruba) | 0.799137 | 0.799168 | 0.803184 | 0.9523 | `́` U+0301×13433 `̀` U+0300×12093 `̨` U+0328×11 `̈` U+0308×4 `̣` U+0323×2 `̂` U+0302×1 |
| hin_Deva | in(bolnagri) | 1.0 | 1.0 | 1.0 | 1.1763 | - |
| hin_Deva | in | 1.0 | 1.0 | 1.0 | 1.1031 | - |
| tha_Thai | th | 1.0 | 1.0 | 1.0 | 1.0603 | - |
| lao_Laoo | la | 1.0 | 1.0 | 1.0 | 1.0442 | - |
| jav_Latn | id(javanese) | 0.0 | 0.0 | 0.004208 | 1.1351 | `a` U+0061×19711 `n` U+006E×13650 `i` U+0069×9713 `e` U+0065×8273 `g` U+0067×7313 `k` U+006B×6172 |
| jav_Latn | us | 0.999798 | 0.999868 | 0.999803 | 1.0295 | `́` U+0301×15 `̈` U+0308×4 `̆` U+0306×2 `̃` U+0303×1 `̧` U+0327×1 |

## All languages

| code | IME | native layout | n_native | cov_L | cov_L core | cov_all | kpc | any layout | cov_L | kpc |
|---|---|---|---|---|---|---|---|---|---|---|
| ace_Arab |  | id(melayu-phoneticx) | 5 | 0.999758 | 0.999758 | 0.996973 | 1.1145 | id(melayu-phoneticx) | 0.999758 | 1.1145 |
| ace_Latn |  | id | 1 | 0.981273 | 0.981297 | 0.981745 | 1.0293 | ch | 1.0 | 1.0233 |
| acm_Arab |  | ara(azerty) | 12 | 1.0 | 1.0 | 1.0 | 1.0087 | ara(azerty) | 1.0 | 1.0087 |
| acq_Arab |  | ara(azerty) | 12 | 1.0 | 1.0 | 1.0 | 1.0121 | ara(azerty) | 1.0 | 1.0121 |
| aeb_Arab |  | ara(azerty) | 12 | 1.0 | 1.0 | 1.0 | 1.0143 | ara(azerty) | 1.0 | 1.0143 |
| afr_Latn |  | - | 0 | - | - | - | - | fr(afnor) | 1.0 | 1.0294 |
| ajp_Arab |  | ara(azerty) | 12 | 1.0 | 1.0 | 0.999978 | 1.0086 | ara(azerty) | 1.0 | 1.0086 |
| aka_Latn |  | gh(akan) | 1 | 0.993828 | 0.993898 | 0.994003 | 1.034 | ml(us-intl) | 0.993998 | 1.1266 |
| als_Latn |  | al | 2 | 1.0 | 1.0 | 1.0 | 0.9403 | al | 1.0 | 0.9403 |
| amh_Ethi | yes | et | 1 | 0.282138 | 0.282333 | 0.303197 | 1.0365 | et | 0.282138 | 1.0365 |
| apc_Arab |  | ara(azerty) | 12 | 1.0 | 1.0 | 1.0 | 1.0107 | ara(azerty) | 1.0 | 1.0107 |
| arb_Arab |  | ara(azerty) | 13 | 1.0 | 1.0 | 1.0 | 1.0148 | ara(azerty) | 1.0 | 1.0148 |
| arb_Latn |  | - | 0 | - | - | - | - | sk | 0.999992 | 1.0226 |
| ars_Arab |  | ara(azerty) | 12 | 1.0 | 1.0 | 1.0 | 1.0148 | ara(azerty) | 1.0 | 1.0148 |
| ary_Arab |  | ara(azerty) | 13 | 1.0 | 1.0 | 1.0 | 1.0068 | ara(azerty) | 1.0 | 1.0068 |
| arz_Arab |  | ara(azerty) | 12 | 0.999989 | 1.0 | 0.99999 | 1.006 | id(melayu-phoneticx) | 1.0 | 1.1501 |
| asm_Beng |  | in(asm-kagapa) | 1 | 0.999944 | 0.999944 | 0.999048 | 1.247 | in(ben_baishakhi) | 0.999944 | 1.2481 |
| ast_Latn |  | es(ast) | 1 | 0.999991 | 1.0 | 0.999992 | 1.0363 | es | 1.0 | 1.0363 |
| awa_Deva |  | in | 1 | 1.0 | 1.0 | 1.0 | 1.1285 | in | 1.0 | 1.1285 |
| ayr_Latn |  | - | 0 | - | - | - | - | fi(classic) | 1.0 | 1.0203 |
| azb_Arab |  | ir(azb) | 1 | 1.0 | 1.0 | 1.0 | 1.0143 | ir(azb) | 1.0 | 1.0143 |
| azj_Latn |  | az | 1 | 0.999883 | 0.99993 | 0.999886 | 0.9834 | fi | 1.0 | 1.1751 |
| bak_Cyrl |  | ru(bak) | 1 | 0.999982 | 1.0 | 0.999983 | 1.0151 | ru(bak) | 0.999982 | 1.0151 |
| bam_Latn |  | ml | 1 | 0.991316 | 0.991315 | 0.991582 | 1.1386 | ml(us-mac) | 1.0 | 1.1384 |
| ban_Latn |  | id | 1 | 0.99712 | 0.997169 | 0.99719 | 1.028 | fr(bepo) | 1.0 | 1.023 |
| bel_Cyrl |  | by(phonetic) | 4 | 1.0 | 1.0 | 1.0 | 0.9931 | by(phonetic) | 1.0 | 0.9931 |
| bem_Latn |  | - | 0 | - | - | - | - | fr(afnor) | 1.0 | 1.0248 |
| ben_Beng |  | in(ben-kagapa) | 9 | 1.0 | 1.0 | 0.999991 | 1.14 | in(asm-kagapa) | 1.0 | 1.14 |
| bho_Deva |  | in | 1 | 1.0 | 1.0 | 1.0 | 1.1067 | in | 1.0 | 1.1067 |
| bjn_Arab |  | id(melayu-phoneticx) | 5 | 0.98987 | 0.989879 | 0.990246 | 1.0866 | id(melayu-phoneticx) | 0.98987 | 1.0866 |
| bjn_Latn |  | id | 1 | 0.999853 | 0.999922 | 0.999857 | 1.0305 | fr(bepo_afnor) | 1.0 | 1.0287 |
| bod_Tibt |  | cn(tib) | 2 | 0.999972 | 1.0 | 0.999979 | 1.0806 | bt | 1.0 | 1.0843 |
| bos_Latn |  | ba(alternatequotes) | 6 | 1.0 | 1.0 | 1.0 | 0.9981 | ba(alternatequotes) | 1.0 | 0.9981 |
| bug_Latn |  | id | 1 | 0.971394 | 0.971444 | 0.972572 | 1.0298 | fr(afnor) | 1.0 | 1.0001 |
| bul_Cyrl |  | bg | 4 | 1.0 | 1.0 | 1.0 | 1.0172 | bg | 1.0 | 1.0172 |
| cat_Latn |  | es(cat) | 1 | 1.0 | 1.0 | 1.0 | 1.0266 | fr(oci) | 1.0 | 1.0207 |
| ceb_Latn |  | ph | 5 | 0.999954 | 1.0 | 0.999955 | 1.0283 | fr(bepo_latin9) | 1.0 | 1.026 |
| ces_Latn |  | cz | 9 | 1.0 | 1.0 | 1.0 | 0.9059 | cz | 1.0 | 0.9059 |
| cjk_Latn |  | - | 0 | - | - | - | - | cz | 1.0 | 1.0233 |
| ckb_Arab |  | iq(ku_ara) | 2 | 0.999907 | 0.999907 | 0.99991 | 1.0635 | iq(ku_ara) | 0.999907 | 1.0635 |
| crh_Latn |  | ua(crh) | 3 | 1.0 | 1.0 | 1.0 | 0.9636 | ua(crh) | 1.0 | 0.9636 |
| cym_Latn |  | - | 0 | - | - | - | - | fr(bepo_latin9) | 1.0 | 1.0291 |
| dan_Latn |  | dk(dvorak) | 6 | 0.999991 | 1.0 | 0.999991 | 1.0175 | fi(classic) | 1.0 | 1.0331 |
| deu_Latn |  | de(e1) | 28 | 1.0 | 1.0 | 1.0 | 1.0467 | de(e1) | 1.0 | 1.0467 |
| dik_Latn |  | - | 0 | - | - | - | - | ml(fr-oss) | 0.997002 | 1.1857 |
| dyu_Latn |  | - | 0 | - | - | - | - | ml(fr-oss) | 1.0 | 0.9982 |
| dzo_Tibt |  | bt | 1 | 1.0 | 1.0 | 1.0 | 1.0671 | bt | 1.0 | 1.0671 |
| ell_Grek |  | gr(simple) | 4 | 1.0 | 1.0 | 0.999905 | 1.0207 | gr(simple) | 1.0 | 1.0207 |
| eng_Latn |  | gb(dvorak) | 61 | 1.0 | 1.0 | 1.0 | 1.0325 | fr(bepo) | 1.0 | 1.0304 |
| epo_Latn |  | br(nativo-epo) | 4 | 1.0 | 1.0 | 1.0 | 1.0083 | br(nativo-epo) | 1.0 | 1.0083 |
| est_Latn |  | ee | 4 | 1.0 | 1.0 | 1.0 | 0.9941 | ee | 1.0 | 0.9941 |
| eus_Latn |  | - | 0 | - | - | - | - | cz | 1.0 | 1.0236 |
| ewe_Latn |  | tg | 2 | 0.999642 | 0.999682 | 0.99965 | 1.1464 | tg | 0.999642 | 1.1464 |
| fao_Latn |  | fo | 2 | 0.999983 | 1.0 | 0.999983 | 1.0242 | fi(classic) | 1.0 | 1.0656 |
| fij_Latn |  | - | 0 | - | - | - | - | fr(bepo) | 1.0 | 1.0272 |
| fin_Latn |  | fi | 5 | 1.0 | 1.0 | 1.0 | 0.9785 | ee | 1.0 | 0.9782 |
| fon_Latn |  | tg | 1 | 0.998801 | 0.998947 | 0.998827 | 1.2473 | tg | 0.998801 | 1.2473 |
| fra_Latn |  | fr(afnor) | 38 | 1.0 | 1.0 | 1.0 | 0.9878 | fr(afnor) | 1.0 | 0.9878 |
| fur_Latn |  | it(fur) | 1 | 0.999975 | 1.0 | 0.999976 | 1.0198 | fr(bepo_afnor) | 1.0 | 1.016 |
| fuv_Latn |  | gh(fula) | 1 | 0.987761 | 0.987821 | 0.988093 | 1.1636 | cm(qwerty) | 0.999969 | 1.0588 |
| gaz_Latn |  | - | 0 | - | - | - | - | fr(bre) | 1.0 | 1.0174 |
| gla_Latn |  | gb(gla) | 1 | 0.999993 | 1.0 | 0.999993 | 1.0434 | fr(afnor) | 1.0 | 1.0226 |
| gle_Latn |  | ie(CloGaelach) | 1 | 0.999977 | 1.0 | 0.999978 | 1.028 | hu | 1.0 | 0.9586 |
| glg_Latn |  | - | 0 | - | - | - | - | hu | 1.0 | 1.0047 |
| grn_Latn |  | - | 0 | - | - | - | - | br(nativo-us) | 0.999974 | 1.0446 |
| guj_Gujr |  | in(guj) | 2 | 1.0 | 1.0 | 1.0 | 1.1286 | in(guj) | 1.0 | 1.1286 |
| hat_Latn |  | - | 0 | - | - | - | - | fr(bepo_latin9) | 1.0 | 1.0137 |
| hau_Latn |  | gh(hausa) | 2 | 0.994891 | 0.994917 | 0.99502 | 1.1494 | ie(UnicodeExpert) | 0.999991 | 1.0435 |
| heb_Hebr |  | il(biblical) | 5 | 1.0 | 1.0 | 1.0 | 1.0 | il(biblical) | 1.0 | 1.0 |
| hin_Deva |  | in | 4 | 1.0 | 1.0 | 1.0 | 1.1031 | in | 1.0 | 1.1031 |
| hne_Deva |  | in | 1 | 1.0 | 1.0 | 1.0 | 1.1231 | in(marathi) | 1.0 | 1.1217 |
| hrv_Latn |  | hr(alternatequotes) | 6 | 1.0 | 1.0 | 1.0 | 1.0013 | me(latinalternatequotes) | 1.0 | 1.0013 |
| hun_Latn |  | hu | 20 | 1.0 | 1.0 | 1.0 | 0.9202 | hu | 1.0 | 0.9202 |
| hye_Armn |  | am(phonetic) | 6 | 1.0 | 1.0 | 1.0 | 1.0223 | am(phonetic) | 1.0 | 1.0223 |
| ibo_Latn |  | ng(igbo) | 1 | 0.998133 | 0.998218 | 0.9982 | 0.9248 | fr(bepo_afnor) | 1.0 | 1.1371 |
| ilo_Latn |  | ph | 5 | 0.999977 | 1.0 | 0.999978 | 1.028 | cz | 1.0 | 1.0263 |
| ind_Latn |  | id | 1 | 0.999589 | 0.999631 | 0.9996 | 1.0313 | fr(bepo) | 1.0 | 1.0285 |
| isl_Latn |  | is(dvorak) | 4 | 1.0 | 1.0 | 1.0 | 1.1339 | ee | 1.0 | 1.0754 |
| ita_Latn |  | it(scn) | 7 | 1.0 | 1.0 | 1.0 | 1.019 | fr(bepo) | 1.0 | 1.0181 |
| jav_Latn |  | id | 1 | 0.999798 | 0.999868 | 0.999803 | 1.0295 | fr(afnor) | 1.0 | 1.0286 |
| jpn_Jpan | yes | jp(kana) | 2 | 0.137469 | 0.141126 | 0.185696 | 1.3609 | jp(kana) | 0.137469 | 1.3609 |
| kab_Latn |  | dz(qwerty-us-deadkeys) | 4 | 1.0 | 1.0 | 1.0 | 1.0848 | dz(qwerty-us-deadkeys) | 1.0 | 1.0848 |
| kac_Latn |  | - | 0 | - | - | - | - | fr(bre) | 1.0 | 1.018 |
| kam_Latn |  | - | 0 | - | - | - | - | ke(kik) | 1.0 | 0.9871 |
| kan_Knda |  | in(kan) | 2 | 1.0 | 1.0 | 1.0 | 1.0432 | in(kan) | 1.0 | 1.0432 |
| kas_Arab |  | - | 0 | - | - | - | - | pk(pak_urdu_phonetic) | 0.963018 | 1.1647 |
| kas_Deva |  | - | 0 | - | - | - | - | in | 1.0 | 1.1143 |
| kat_Geor |  | ge(ergonomic) | 5 | 1.0 | 1.0 | 1.0 | 1.0003 | ge(ergonomic) | 1.0 | 1.0003 |
| kaz_Cyrl |  | kz(ext) | 4 | 1.0 | 1.0 | 1.0 | 1.0078 | kz(ext) | 1.0 | 1.0078 |
| kbp_Latn |  | tg | 1 | 0.999526 | 0.999587 | 0.999542 | 1.3505 | tg | 0.999526 | 1.3505 |
| kea_Latn |  | - | 0 | - | - | - | - | sk | 1.0 | 1.0139 |
| khk_Cyrl |  | mn | 1 | 1.0 | 1.0 | 1.0 | 0.9971 | kz(ext) | 1.0 | 0.9828 |
| khm_Khmr |  | kh | 1 | 1.0 | 1.0 | 1.0 | 1.2074 | kh | 1.0 | 1.2074 |
| kik_Latn |  | ke(kik) | 1 | 1.0 | 1.0 | 1.0 | 0.9114 | ke(kik) | 1.0 | 0.9114 |
| kin_Latn |  | - | 0 | - | - | - | - | fr(afnor) | 1.0 | 1.0251 |
| kir_Cyrl |  | kg | 2 | 1.0 | 1.0 | 1.0 | 1.0167 | kz(ext) | 1.0 | 1.0084 |
| kmb_Latn |  | - | 0 | - | - | - | - | es(dvorak) | 1.0 | 1.0285 |
| kmr_Latn |  | iq(ku_alt) | 14 | 1.0 | 1.0 | 1.0 | 1.0283 | fr(bepo) | 1.0 | 0.9825 |
| knc_Arab |  | - | 0 | - | - | - | - | pk(pak_urdu_phonetic) | 0.999875 | 1.3962 |
| knc_Latn |  | - | 0 | - | - | - | - | cm(mmuock) | 0.983541 | 1.1275 |
| kon_Latn |  | - | 0 | - | - | - | - | fr(bepo) | 1.0 | 1.0243 |
| kor_Hang | yes | - | 0 | - | - | - | - | ara(buckwalter) | 0.0 | 1.0 |
| lao_Laoo |  | la(stea) | 2 | 1.0 | 1.0 | 1.0 | 1.0358 | la(stea) | 1.0 | 1.0358 |
| lij_Latn |  | - | 0 | - | - | - | - | fr(afnor) | 1.0 | 1.0372 |
| lim_Latn |  | - | 0 | - | - | - | - | fr(afnor) | 1.0 | 1.0267 |
| lin_Latn |  | - | 0 | - | - | - | - | fr(bepo_latin9) | 1.0 | 1.0238 |
| lit_Latn |  | lt | 7 | 1.0 | 1.0 | 1.0 | 0.958 | lt(sgs) | 1.0 | 0.958 |
| lmo_Latn |  | - | 0 | - | - | - | - | fr(afnor) | 1.0 | 1.0177 |
| ltg_Latn |  | lv(ergonomic) | 7 | 0.999957 | 0.999957 | 0.999958 | 0.9799 | nz(mao) | 1.0 | 1.057 |
| ltz_Latn |  | - | 0 | - | - | - | - | cz | 1.0 | 1.0534 |
| lua_Latn |  | - | 0 | - | - | - | - | fr(bepo_latin9) | 1.0 | 1.0249 |
| lug_Latn |  | - | 0 | - | - | - | - | fr(afnor) | 1.0 | 1.0241 |
| luo_Latn |  | - | 0 | - | - | - | - | fr(afnor) | 1.0 | 1.0287 |
| lus_Latn |  | - | 0 | - | - | - | - | fr(bepo) | 1.0 | 1.0259 |
| lvs_Latn |  | lv(ergonomic) | 7 | 0.999984 | 1.0 | 0.999984 | 0.9289 | nz(mao) | 1.0 | 1.0601 |
| mag_Deva |  | in | 1 | 1.0 | 1.0 | 1.0 | 1.1247 | in | 1.0 | 1.1247 |
| mai_Deva |  | in | 1 | 1.0 | 1.0 | 1.0 | 1.1557 | in | 1.0 | 1.1557 |
| mal_Mlym |  | in(mal_enhanced) | 4 | 1.0 | 1.0 | 1.0 | 1.1341 | in(mal_enhanced) | 1.0 | 1.1341 |
| mar_Deva |  | in | 3 | 1.0 | 1.0 | 1.0 | 1.1184 | in | 1.0 | 1.1184 |
| min_Arab |  | id(melayu-phoneticx) | 5 | 0.990132 | 0.990151 | 0.990503 | 1.0781 | id(melayu-phoneticx) | 0.990132 | 1.0781 |
| min_Latn |  | id | 1 | 0.999821 | 0.999906 | 0.999826 | 1.0292 | fr(bepo) | 1.0 | 1.0276 |
| mkd_Cyrl |  | mk | 2 | 1.0 | 1.0 | 1.0 | 1.0217 | mk | 1.0 | 1.0217 |
| mlt_Latn |  | mt(alt-gb) | 4 | 0.999984 | 1.0 | 0.999985 | 1.0612 | me(latinyz) | 1.0 | 1.0742 |
| mni_Beng |  | - | 0 | - | - | - | - | in(ben_baishakhi) | 1.0 | 1.162 |
| mos_Latn |  | - | 0 | - | - | - | - | tg | 0.99997 | 1.1126 |
| mri_Latn |  | nz(mao) | 1 | 1.0 | 1.0 | 1.0 | 1.0295 | lv(modern) | 1.0 | 0.983 |
| mya_Mymr |  | mm | 2 | 0.999993 | 1.0 | 0.999993 | 1.1359 | mm | 0.999993 | 1.1359 |
| nld_Latn |  | be | 10 | 0.999992 | 1.0 | 0.999992 | 1.0355 | fr(bepo_latin9) | 1.0 | 1.0255 |
| nno_Latn |  | no(dvorak) | 9 | 1.0 | 1.0 | 1.0 | 1.0115 | no(dvorak) | 1.0 | 1.0115 |
| nob_Latn |  | no(colemak_dh) | 9 | 1.0 | 1.0 | 1.0 | 1.0367 | fi(classic) | 1.0 | 1.0218 |
| npi_Deva |  | in | 2 | 1.0 | 1.0 | 1.0 | 1.1267 | in(marathi) | 1.0 | 1.1266 |
| nso_Latn |  | - | 0 | - | - | - | - | cz | 1.0 | 0.9977 |
| nus_Latn |  | - | 0 | - | - | - | - | gh(gillbt) | 0.942436 | 1.1218 |
| nya_Latn |  | - | 0 | - | - | - | - | fr(afnor) | 1.0 | 1.0255 |
| oci_Latn |  | fr(oci) | 1 | 0.999992 | 1.0 | 0.999992 | 1.0154 | it(scn) | 1.0 | 1.0119 |
| ory_Orya |  | in(ori-bolnagri) | 3 | 1.0 | 1.0 | 1.0 | 1.1701 | in(ori-bolnagri) | 1.0 | 1.1701 |
| pag_Latn |  | ph | 5 | 0.999953 | 1.0 | 0.999954 | 1.0359 | fr(bepo) | 1.0 | 1.0336 |
| pan_Guru |  | in(guru) | 2 | 1.0 | 1.0 | 1.0 | 1.1655 | in(guru) | 1.0 | 1.1655 |
| pap_Latn |  | - | 0 | - | - | - | - | hu | 1.0 | 1.0251 |
| pbt_Arab |  | af(ps) | 2 | 1.0 | 1.0 | 0.999267 | 1.1233 | af(ps) | 1.0 | 1.1233 |
| pes_Arab |  | ir | 5 | 1.0 | 1.0 | 1.0 | 1.0183 | ir | 1.0 | 1.0183 |
| plt_Latn |  | - | 0 | - | - | - | - | fr(afnor) | 1.0 | 1.0224 |
| pol_Latn |  | pl(dvorak) | 8 | 1.0 | 1.0 | 1.0 | 1.0365 | by(latin) | 1.0 | 1.0365 |
| por_Latn |  | br(dvorak) | 13 | 1.0 | 1.0 | 1.0 | 1.0257 | br(dvorak) | 1.0 | 1.0257 |
| prs_Arab |  | af(fa-olpc) | 5 | 1.0 | 1.0 | 1.0 | 1.0153 | af(fa-olpc) | 1.0 | 1.0153 |
| quy_Latn |  | - | 0 | - | - | - | - | es(dvorak) | 1.0 | 1.0185 |
| ron_Latn |  | ro(std) | 6 | 1.0 | 1.0 | 1.0 | 0.9666 | ro(std) | 1.0 | 0.9666 |
| run_Latn |  | - | 0 | - | - | - | - | fr(afnor) | 1.0 | 1.0261 |
| rus_Cyrl |  | ru(phonetic_dvorak) | 22 | 1.0 | 1.0 | 1.0 | 1.0124 | ru(phonetic_dvorak) | 1.0 | 1.0124 |
| sag_Latn |  | - | 0 | - | - | - | - | ch(fr) | 1.0 | 1.0128 |
| san_Deva |  | in(san-kagapa) | 1 | 1.0 | 1.0 | 1.0 | 1.2416 | in | 1.0 | 1.1473 |
| sat_Olck |  | in(sat) | 1 | 1.0 | 1.0 | 1.0 | 1.1124 | in(sat) | 1.0 | 1.1124 |
| scn_Latn |  | it(scn) | 1 | 0.999991 | 1.0 | 0.999992 | 1.0163 | fr(afnor) | 1.0 | 1.0247 |
| shn_Mymr |  | mm(shn) | 2 | 1.0 | 1.0 | 0.999994 | 1.1788 | mm(shn) | 1.0 | 1.1788 |
| sin_Sinh |  | lk | 1 | 1.0 | 1.0 | 1.0 | 1.4472 | lk | 1.0 | 1.4472 |
| slk_Latn |  | sk | 4 | 1.0 | 1.0 | 1.0 | 0.9336 | sk | 1.0 | 0.9336 |
| slv_Latn |  | si(alternatequotes) | 3 | 1.0 | 1.0 | 1.0 | 0.9984 | lt(sgs) | 1.0 | 0.9979 |
| smo_Latn |  | - | 0 | - | - | - | - | fr(afnor) | 1.0 | 1.0359 |
| sna_Latn |  | - | 0 | - | - | - | - | fr(bre) | 1.0 | 1.0106 |
| snd_Arab |  | pk(snd) | 1 | 0.999762 | 0.999773 | 0.999771 | 1.0769 | pk(snd) | 0.999762 | 1.0769 |
| som_Latn |  | - | 0 | - | - | - | - | fr(bre) | 1.0 | 1.0227 |
| sot_Latn |  | - | 0 | - | - | - | - | fr(afnor) | 1.0 | 1.0269 |
| spa_Latn |  | es(winkeys) | 10 | 1.0 | 1.0 | 1.0 | 1.0228 | hu | 1.0 | 1.0072 |
| srd_Latn |  | - | 0 | - | - | - | - | fr(afnor) | 1.0 | 1.0191 |
| srp_Cyrl |  | me(cyrillicalternatequotes) | 7 | 1.0 | 1.0 | 1.0 | 1.0236 | me(cyrillicalternatequotes) | 1.0 | 1.0236 |
| ssw_Latn |  | - | 0 | - | - | - | - | fr(bre) | 1.0 | 1.0224 |
| sun_Latn |  | id | 1 | 0.9881 | 0.988143 | 0.988401 | 1.0294 | fr(bepo_latin9) | 1.0 | 1.0153 |
| swe_Latn |  | se(us_dvorak) | 8 | 1.0 | 1.0 | 1.0 | 0.9832 | se(us_dvorak) | 1.0 | 0.9832 |
| swh_Latn |  | ke | 1 | 0.999991 | 1.0 | 0.999991 | 1.0291 | lt(std) | 1.0 | 1.0283 |
| szl_Latn |  | pl(szl) | 1 | 1.0 | 1.0 | 1.0 | 1.0373 | pl(szl) | 1.0 | 1.0373 |
| tam_Taml |  | in(tamilnet) | 5 | 1.0 | 1.0 | 1.0 | 1.0307 | in(tamilnet) | 1.0 | 1.0307 |
| taq_Latn |  | - | 0 | - | - | - | - | dz(azerty-deadkeys) | 0.983853 | 1.128 |
| taq_Tfng |  | - | 0 | - | - | - | - | dz(ber) | 0.999374 | 1.1293 |
| tat_Cyrl |  | ru(tt) | 1 | 1.0 | 1.0 | 1.0 | 1.0343 | ru(xal) | 1.0 | 1.0248 |
| tel_Telu |  | in(tel) | 3 | 1.0 | 1.0 | 1.0 | 1.059 | in(tel) | 1.0 | 1.059 |
| tgk_Cyrl |  | tj(legacy) | 2 | 0.999992 | 0.999992 | 0.999992 | 1.0752 | tj(legacy) | 0.999992 | 1.0752 |
| tgl_Latn |  | ph | 5 | 0.999956 | 1.0 | 0.999957 | 1.0279 | fr(bepo) | 1.0 | 1.0251 |
| tha_Thai |  | th(tis) | 4 | 1.0 | 1.0 | 1.0 | 1.0603 | th(tis) | 1.0 | 1.0603 |
| tir_Ethi | yes | - | 0 | - | - | - | - | et | 0.17306 | 1.0686 |
| tpi_Latn |  | - | 0 | - | - | - | - | fr(bepo) | 1.0 | 1.0245 |
| tsn_Latn |  | bw | 1 | 0.999985 | 1.0 | 0.999985 | 1.0265 | fr(bepo_latin9) | 1.0 | 1.0253 |
| tso_Latn |  | - | 0 | - | - | - | - | fr(afnor) | 1.0 | 1.0258 |
| tuk_Latn |  | tm | 2 | 0.999985 | 0.999985 | 0.999985 | 0.9179 | de(tr) | 1.0 | 1.0219 |
| tum_Latn |  | - | 0 | - | - | - | - | fr(bepo) | 1.0 | 1.0211 |
| tur_Latn |  | tr(alt) | 6 | 1.0 | 1.0 | 1.0 | 1.069 | ua(crh_alt) | 1.0 | 1.0686 |
| twi_Latn |  | gh(akan) | 1 | 0.999206 | 0.999287 | 0.999227 | 1.0328 | ml(us-intl) | 0.999357 | 1.1285 |
| tzm_Tfng |  | - | 0 | - | - | - | - | ma(tifinagh-extended) | 1.0 | 1.0372 |
| uig_Arab |  | cn(ug) | 1 | 1.0 | 1.0 | 1.0 | 0.998 | cn(ug) | 1.0 | 0.998 |
| ukr_Cyrl |  | ua(typewriter) | 8 | 1.0 | 1.0 | 1.0 | 1.0076 | ua(typewriter) | 1.0 | 1.0076 |
| umb_Latn |  | - | 0 | - | - | - | - | pl(szl) | 1.0 | 1.0333 |
| urd_Arab |  | pk(pak_urdu_phonetic) | 7 | 1.0 | 1.0 | 1.0 | 1.063 | pk(pak_urdu_phonetic) | 1.0 | 1.063 |
| uzn_Latn |  | uz(latin) | 1 | 0.999992 | 1.0 | 0.999992 | 1.0235 | tw | 1.0 | 1.0231 |
| vec_Latn |  | - | 0 | - | - | - | - | it(scn) | 1.0 | 1.0458 |
| vie_Latn |  | vn(fr) | 3 | 0.999993 | 1.0 | 0.999993 | 1.0377 | de(e1) | 1.0 | 1.2184 |
| war_Latn |  | ph | 5 | 0.99997 | 1.0 | 0.999971 | 1.0271 | fr(bepo_latin9) | 1.0 | 1.0251 |
| wol_Latn |  | sn | 1 | 0.987521 | 0.98754 | 0.987865 | 1.0135 | it(scn) | 1.0 | 1.029 |
| xho_Latn |  | - | 0 | - | - | - | - | fr(bepo) | 1.0 | 1.0279 |
| ydd_Hebr |  | - | 0 | - | - | - | - | il(biblical) | 1.0 | 1.0 |
| yor_Latn |  | ng(yoruba) | 1 | 0.799137 | 0.799168 | 0.803184 | 0.9523 | fr(bepo_afnor) | 1.0 | 1.1827 |
| yue_Hant | yes | - | 0 | - | - | - | - | fr(afnor) | 0.000704 | 1.5287 |
| zho_Hans | yes | - | 0 | - | - | - | - | fr(afnor) | 0.000679 | 1.6248 |
| zho_Hant | yes | - | 0 | - | - | - | - | fr(afnor) | 0.000608 | 1.4015 |
| zsm_Latn |  | id | 1 | 0.999838 | 0.999911 | 0.999841 | 1.0272 | cz | 1.0 | 1.0268 |
| zul_Latn |  | - | 0 | - | - | - | - | fr(afnor) | 1.0 | 1.0262 |
