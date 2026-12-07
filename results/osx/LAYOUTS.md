# osx layouts (CLDR 43)

Parsed 136 layout files from `data/cldr43/keyboards/osx/`. `lang`/`script` come from the locale (script = explicit subtag, else langcodes likely-subtags). `FLORES matches` = texts for which the layout counts as native (language equal to the text's language or its ISO 639 macrolanguage, and same script).

Columns: producible = distinct producible strings (after NFD); dead = deadkey outputs only reachable via transforms; transforms = simple transforms parsed (unresolved = `from` not decomposable into key outputs); skipped keyMaps = Cmd/bare-Ctrl layers ignored.

| file | name | lang | script | producible | dead | transforms (unresolved) | keyMaps (skipped) | FLORES matches | issues |
|---|---|---|---|---|---|---|---|---|---|
| ar-t-k0-osx-azerty | Arabic-AZERTY | ar | Arab | 166 | 0 | 0 (0) | 8 (2) | acm_Arab, acq_Arab, aeb_Arab, ajp_Arab, apc_Arab, arb_Arab, ars_Arab, ary_Arab, arz_Arab |  |
| ar-t-k0-osx-qwerty-var | Arabic PC | ar | Arab | 167 | 0 | 0 (0) | 8 (2) | acm_Arab, acq_Arab, aeb_Arab, ajp_Arab, apc_Arab, arb_Arab, ars_Arab, ary_Arab, arz_Arab |  |
| ar-t-k0-osx-qwerty | Arabic-QWERTY | ar | Arab | 114 | 1 | 11 (0) | 8 (3) | acm_Arab, acq_Arab, aeb_Arab, ajp_Arab, apc_Arab, arb_Arab, ars_Arab, ary_Arab, arz_Arab |  |
| ar-t-k0-osx-var | Arabic-North_Africa | ar | Arab | 164 | 0 | 0 (0) | 8 (2) | acm_Arab, acq_Arab, aeb_Arab, ajp_Arab, apc_Arab, arb_Arab, ars_Arab, ary_Arab, arz_Arab |  |
| ar-t-k0-osx | Arabic | ar | Arab | 164 | 0 | 0 (0) | 8 (2) | acm_Arab, acq_Arab, aeb_Arab, ajp_Arab, apc_Arab, arb_Arab, ars_Arab, ary_Arab, arz_Arab |  |
| az-t-k0-osx | Azeri | az | Latn | 687 | 25 | 502 (1) | 8 (1) | azj_Latn |  |
| be-t-k0-osx | Byelorussian | be | Cyrl | 199 | 0 | 0 (0) | 10 (1) | bel_Cyrl |  |
| bg-t-k0-osx-qwerty | Bulgarian - Phonetic | bg | Cyrl | 213 | 3 | 45 (1) | 10 (4) | bul_Cyrl |  |
| bg-t-k0-osx | Bulgarian | bg | Cyrl | 208 | 2 | 33 (0) | 10 (4) | bul_Cyrl |  |
| bn-t-k0-osx-qwerty | Bangla-QWERTY | bn | Beng | 225 | 0 | 2 (0) | 7 (0) | ben_Beng |  |
| bn-t-k0-osx | Bangla | bn | Beng | 204 | 0 | 2 (0) | 7 (1) | ben_Beng |  |
| bo-t-k0-osx-qwerty | Tibetan-QWERTY | bo | Tibt | 258 | 0 | 63 (0) | 7 (0) | bod_Tibt |  |
| bo-t-k0-osx | TibetanOtaniUS | bo | Tibt | 246 | 0 | 42 (0) | 7 (0) | bod_Tibt |  |
| chr-t-k0-osx-qwerty | Cherokee-QWERTY | chr | Cher | 813 | 25 | 612 (0) | 7 (0) | - |  |
| chr-t-k0-osx | Cherokee-Nation | chr | Cher | 809 | 25 | 533 (0) | 7 (0) | - |  |
| ckb-t-k0-osx | Kurdish-Sorani | ckb | Arab | 108 | 0 | 0 (0) | 8 (3) | ckb_Arab |  |
| cs-t-k0-osx-qwerty | Czech-QWERTY | cs | Latn | 224 | 9 | 97 (0) | 10 (4) | ces_Latn |  |
| cs-t-k0-osx | Czech | cs | Latn | 224 | 9 | 97 (0) | 10 (4) | ces_Latn |  |
| cy-t-k0-osx | Welsh | cy | Latn | 675 | 23 | 498 (0) | 8 (1) | cym_Latn |  |
| da-t-k0-osx | Danish | da | Latn | 222 | 5 | 53 (0) | 8 (2) | dan_Latn |  |
| de-AT-t-k0-osx | Austrian | de | Latn | 226 | 5 | 53 (0) | 14 (6) | deu_Latn |  |
| de-BE-t-k0-osx | Belgian | de | Latn | 213 | 5 | 53 (0) | 8 (2) | deu_Latn |  |
| de-CH-t-k0-osx | Swiss German | de | Latn | 218 | 5 | 49 (0) | 10 (4) | deu_Latn |  |
| de-t-k0-osx | German | de | Latn | 226 | 5 | 53 (0) | 14 (6) | deu_Latn |  |
| el-POLYTON-t-k0-osx | Greek Polytonic | el | Grek | 370 | 16 | 378 (0) | 10 (4) | ell_Grek |  |
| el-t-k0-osx | Greek | el | Grek | 181 | 3 | 26 (0) | 10 (4) | ell_Grek |  |
| en-AU-t-k0-osx | Australian | en | Latn | 223 | 5 | 53 (0) | 8 (2) | eng_Latn |  |
| en-CA-t-k0-osx | Canadian | en | Latn | 253 | 5 | 53 (0) | 8 (1) | eng_Latn |  |
| en-GB-t-k0-osx-var | British-PC | en | Latn | 254 | 5 | 53 (0) | 8 (1) | eng_Latn |  |
| en-GB-t-k0-osx | British | en | Latn | 219 | 5 | 53 (0) | 8 (2) | eng_Latn |  |
| en-t-k0-osx-colemak | Colemak | en | Latn | 252 | 5 | 48 (0) | 8 (1) | eng_Latn |  |
| en-t-k0-osx-dvorak-qwerty | DVORAK - QWERTY CMD | en | Latn | 223 | 5 | 53 (0) | 10 (4) | eng_Latn |  |
| en-t-k0-osx-dvorak | Dvorak | en | Latn | 223 | 5 | 53 (0) | 8 (2) | eng_Latn |  |
| en-t-k0-osx-dvorakl | Dvorak - Left | en | Latn | 223 | 5 | 53 (0) | 8 (2) | eng_Latn |  |
| en-t-k0-osx-dvorakr | Dvorak - Right | en | Latn | 223 | 5 | 53 (0) | 8 (2) | eng_Latn |  |
| en-t-k0-osx-extended-var | USInternational-PC | en | Latn | 253 | 7 | 79 (0) | 9 (2) | eng_Latn |  |
| en-t-k0-osx-extended | US Extended | en | Latn | 725 | 25 | 535 (0) | 8 (1) | eng_Latn |  |
| en-t-k0-osx | U.S. | en | Latn | 253 | 5 | 53 (0) | 8 (1) | eng_Latn |  |
| es-t-k0-osx-extended | Spanish - ISO | es | Latn | 223 | 5 | 53 (0) | 8 (2) | spa_Latn |  |
| es-t-k0-osx | Spanish | es | Latn | 216 | 5 | 53 (0) | 8 (2) | spa_Latn |  |
| et-t-k0-osx | Estonian | et | Latn | 222 | 6 | 108 (0) | 9 (3) | est_Latn |  |
| fa-AF-t-k0-osx | Afghan Dari | fa | Arab | 172 | 0 | 0 (0) | 6 (2) | pes_Arab, prs_Arab |  |
| fa-t-k0-osx-isiri | Persian-ISIRI 2901 | fa | Arab | 160 | 0 | 0 (0) | 7 (2) | pes_Arab, prs_Arab |  |
| fa-t-k0-osx-qwerty | Persian-QWERTY | fa | Arab | 165 | 0 | 0 (0) | 7 (2) | pes_Arab, prs_Arab |  |
| fa-t-k0-osx | Persian | fa | Arab | 137 | 0 | 0 (0) | 9 (5) | pes_Arab, prs_Arab |  |
| fi-t-k0-osx-extended-var | FinnishSami-PC | fi | Latn | 465 | 16 | 292 (0) | 8 (1) | fin_Latn |  |
| fi-t-k0-osx-extended | Finnish Extended | fi | Latn | 685 | 23 | 500 (0) | 8 (1) | fin_Latn |  |
| fi-t-k0-osx | Finnish | fi | Latn | 222 | 5 | 53 (0) | 8 (2) | fin_Latn |  |
| fo-t-k0-osx | Faroese | fo | Latn | 218 | 5 | 54 (0) | 9 (2) | fao_Latn |  |
| fr-BE-t-k0-osx | Belgian | fr | Latn | 213 | 5 | 53 (0) | 8 (2) | fra_Latn |  |
| fr-CA-t-k0-osx | Canadian - CSA | fr | Latn | 250 | 6 | 56 (0) | 10 (2) | fra_Latn |  |
| fr-CH-t-k0-osx | Swiss French | fr | Latn | 218 | 5 | 49 (0) | 9 (4) | fra_Latn |  |
| fr-t-k0-osx-qwerty | French-PC | fr | Latn | 212 | 5 | 53 (0) | 8 (2) | fra_Latn |  |
| fr-t-k0-osx-var | French - numerical | fr | Latn | 213 | 5 | 53 (0) | 10 (3) | fra_Latn |  |
| fr-t-k0-osx | French | fr | Latn | 213 | 5 | 53 (0) | 8 (2) | fra_Latn |  |
| ga-t-k0-osx-extended | Irish Extended | ga | Latn | 679 | 23 | 497 (0) | 8 (1) | gle_Latn |  |
| ga-t-k0-osx | Irish | ga | Latn | 223 | 7 | 52 (0) | 8 (2) | gle_Latn |  |
| gu-t-k0-osx-qwerty | Gujarati-QWERTY | gu | Gujr | 217 | 0 | 2 (0) | 7 (0) | guj_Gujr |  |
| gu-t-k0-osx | Gujarati | gu | Gujr | 209 | 0 | 2 (0) | 7 (1) | guj_Gujr |  |
| haw-t-k0-osx | Hawaiian | haw | Latn | 216 | 0 | 0 (0) | 8 (1) | - |  |
| he-t-k0-osx-qwerty | Hebrew-QWERTY | he | Hebr | 95 | 0 | 0 (0) | 7 (3) | heb_Hebr |  |
| he-t-k0-osx-var | Hebrew-PC | he | Hebr | 131 | 0 | 0 (0) | 9 (3) | heb_Hebr |  |
| he-t-k0-osx | Hebrew | he | Hebr | 131 | 0 | 0 (0) | 7 (2) | heb_Hebr |  |
| hi-t-k0-osx-qwerty | Devanagari-QWERTY | hi | Deva | 237 | 0 | 12 (0) | 7 (0) | hin_Deva |  |
| hi-t-k0-osx | Devanagari | hi | Deva | 237 | 0 | 2 (0) | 7 (0) | hin_Deva |  |
| hr-t-k0-osx-var | Croatian-PC | hr | Latn | 247 | 7 | 77 (0) | 8 (2) | hrv_Latn |  |
| hr-t-k0-osx | Croatian | hr | Latn | 247 | 7 | 77 (0) | 8 (2) | hrv_Latn |  |
| hu-t-k0-osx-qwerty | Hungarian-QWERTY | hu | Latn | 244 | 3 | 85 (0) | 8 (2) | hun_Latn |  |
| hu-t-k0-osx | Hungarian | hu | Latn | 219 | 5 | 30 (0) | 8 (2) | hun_Latn |  |
| hy-AREVMDA-t-k0-osx | Armenian-Western QWERTY | hyw | Armn (base layer; likely-subtags said Latn) | 187 | 0 | 0 (0) | 9 (3) | - |  |
| hy-t-k0-osx | Armenian-HM QWERTY | hy | Armn | 190 | 0 | 0 (0) | 9 (3) | hye_Armn |  |
| is-t-k0-osx | Icelandic | is | Latn | 223 | 6 | 58 (0) | 8 (2) | isl_Latn |  |
| it-t-k0-osx-extended | Italian - Pro | it | Latn | 221 | 5 | 53 (0) | 8 (2) | ita_Latn |  |
| it-t-k0-osx | Italian | it | Latn | 222 | 5 | 53 (0) | 8 (2) | ita_Latn |  |
| iu-t-k0-osx-nutaaq | Inuktitut-Nutaaq | iu | Cans | 880 | 27 | 625 (0) | 10 (1) | - |  |
| iu-t-k0-osx-qwerty | Inuktitut-QWERTY | iu | Cans | 881 | 25 | 663 (0) | 9 (1) | - |  |
| iu-t-k0-osx-var | Inuttitut Nunavik | iu | Cans | 844 | 25 | 533 (0) | 10 (1) | - |  |
| iu-t-k0-osx | Inuktitut-Nunavut | iu | Cans | 833 | 25 | 581 (0) | 10 (1) | - |  |
| ka-t-k0-osx | Georgian-QWERTY | ka | Geor | 211 | 0 | 0 (0) | 9 (1) | kat_Geor |  |
| kk-t-k0-osx | Kazakh | kk | Cyrl | 205 | 0 | 0 (0) | 10 (4) | kaz_Cyrl |  |
| km-t-k0-osx | Khmer | km | Khmr | 239 | 0 | 0 (0) | 7 (0) | khm_Khmr |  |
| kn-t-k0-osx-qwerty | Kannada-QWERTY | kn | Knda | 213 | 0 | 1 (0) | 7 (0) | kan_Knda |  |
| kn-t-k0-osx | Kannada | kn | Knda | 206 | 0 | 1 (0) | 7 (1) | kan_Knda |  |
| lt-t-k0-osx | Lithuanian | lt | Latn | 217 | 5 | 61 (0) | 8 (2) | lit_Latn |  |
| lv-t-k0-osx | Latvian | lv | Latn | 225 | 6 | 103 (0) | 9 (3) | ltg_Latn, lvs_Latn |  |
| mi-t-k0-osx | Maori | mi | Latn | 216 | 1 | 12 (0) | 8 (1) | mri_Latn |  |
| mk-t-k0-osx | Macedonian | mk | Cyrl | 210 | 3 | 44 (1) | 10 (4) | mkd_Cyrl |  |
| ml-t-k0-osx-qwerty | Malayalam-QWERTY | ml | Mlym | 219 | 0 | 6 (0) | 7 (0) | mal_Mlym |  |
| ml-t-k0-osx | Malayalam | ml | Mlym | 212 | 0 | 6 (0) | 7 (1) | mal_Mlym |  |
| ms-t-k0-osx | Jawi-QWERTY | ms | Arab (base layer; likely-subtags said Latn) | 145 | 1 | 10 (0) | 7 (2) | bjn_Arab, min_Arab |  |
| mt-t-k0-osx | Maltese | mt | Latn | 675 | 23 | 497 (0) | 8 (1) | mlt_Latn |  |
| my-t-k0-osx | Myanmar-QWERTY | my | Mymr | 223 | 0 | 0 (0) | 7 (0) | mya_Mymr |  |
| nb-t-k0-osx-extended-var | NorwegianSami-PC | nb | Latn | 461 | 16 | 288 (0) | 8 (1) | nob_Latn |  |
| nb-t-k0-osx-extended | Norwegian Extended | nb | Latn | 685 | 23 | 500 (0) | 8 (1) | nob_Latn |  |
| nb-t-k0-osx | Norwegian | nb | Latn | 222 | 5 | 53 (0) | 8 (2) | nob_Latn |  |
| ne-t-k0-osx | Nepali | ne | Deva | 218 | 0 | 0 (0) | 7 (1) | npi_Deva |  |
| nl-BE-t-k0-osx | Belgian | nl | Latn | 213 | 5 | 53 (0) | 8 (2) | nld_Latn |  |
| nl-t-k0-osx | Dutch | nl | Latn | 219 | 5 | 53 (0) | 8 (2) | nld_Latn |  |
| or-t-k0-osx-qwerty | Oriya-QWERTY | or | Orya | 214 | 0 | 2 (0) | 7 (0) | ory_Orya |  |
| or-t-k0-osx | Oriya | or | Orya | 205 | 0 | 2 (0) | 7 (1) | ory_Orya |  |
| pa-t-k0-osx-qwerty | Gurmukhi-QWERTY | pa | Guru | 218 | 0 | 0 (0) | 7 (0) | pan_Guru |  |
| pa-t-k0-osx | Gurmukhi | pa | Guru | 209 | 0 | 0 (0) | 7 (1) | pan_Guru |  |
| pl-t-k0-osx-extended | Polish Pro | pl | Latn | 203 | 3 | 35 (0) | 8 (2) | pol_Latn |  |
| pl-t-k0-osx | Polish | pl | Latn | 225 | 5 | 40 (0) | 8 (2) | pol_Latn |  |
| ps-t-k0-osx | Afghan Pashto | ps | Arab | 172 | 0 | 0 (0) | 6 (2) | pbt_Arab |  |
| pt-PT-t-k0-osx | Portuguese | pt | Latn | 221 | 7 | 70 (0) | 8 (2) | por_Latn |  |
| pt-t-k0-osx-extended | Brazilian-ABNT2 | pt | Latn | 263 | 5 | 54 (0) | 8 (1) | por_Latn |  |
| pt-t-k0-osx | Brazilian | pt | Latn | 223 | 5 | 53 (0) | 8 (2) | por_Latn |  |
| ro-t-k0-osx-extended | Romanian-Standard | ro | Latn | 449 | 12 | 274 (0) | 8 (1) | ron_Latn |  |
| ro-t-k0-osx | Romanian | ro | Latn | 222 | 5 | 53 (0) | 8 (2) | ron_Latn |  |
| ru-t-k0-osx-extended | RussianWin | ru | Cyrl | 183 | 0 | 0 (0) | 9 (3) | rus_Cyrl |  |
| ru-t-k0-osx-qwerty | Russian - Phonetic | ru | Cyrl | 164 | 0 | 0 (0) | 7 (3) | rus_Cyrl |  |
| ru-t-k0-osx | Russian | ru | Cyrl | 192 | 0 | 0 (0) | 8 (2) | rus_Cyrl |  |
| se-t-k0-osx | Northern Sami | se | Latn | 642 | 20 | 470 (5) | 8 (1) | - |  |
| si-t-k0-osx-qwerty | Sinhala-QWERTY | si | Sinh | 219 | 0 | 10 (1) | 7 (0) | sin_Sinh |  |
| si-t-k0-osx | Sinhala | si | Sinh | 223 | 0 | 14 (0) | 7 (0) | sin_Sinh |  |
| sk-t-k0-osx-qwerty | Slovak-QWERTY | sk | Latn | 224 | 9 | 97 (0) | 10 (4) | slk_Latn |  |
| sk-t-k0-osx | Slovak | sk | Latn | 224 | 9 | 97 (0) | 10 (4) | slk_Latn |  |
| sl-t-k0-osx | Slovenian | sl | Latn | 247 | 7 | 77 (0) | 8 (2) | slv_Latn |  |
| sr-Latn-t-k0-osx | Serbian-Latin | sr | Latn | 247 | 7 | 77 (0) | 8 (2) | - |  |
| sr-t-k0-osx | Serbian | sr | Cyrl | 210 | 3 | 42 (0) | 10 (4) | srp_Cyrl |  |
| sv-t-k0-osx-extended-var | SwedishSami-PC | sv | Latn | 465 | 16 | 292 (0) | 8 (1) | swe_Latn |  |
| sv-t-k0-osx-extended | Swedish - Pro | sv | Latn | 225 | 5 | 55 (0) | 8 (2) | swe_Latn |  |
| sv-t-k0-osx | Swedish | sv | Latn | 223 | 5 | 53 (0) | 8 (2) | swe_Latn |  |
| te-t-k0-osx-qwerty | Telugu-QWERTY | te | Telu | 214 | 0 | 1 (0) | 7 (0) | tel_Telu |  |
| te-t-k0-osx | Telugu | te | Telu | 207 | 0 | 1 (0) | 7 (1) | tel_Telu |  |
| th-t-k0-osx-patta | Thai-PattaChote | th | Thai | 223 | 0 | 0 (0) | 8 (0) | tha_Thai |  |
| th-t-k0-osx | Thai | th | Thai | 225 | 0 | 0 (0) | 8 (0) | tha_Thai |  |
| tr-t-k0-osx-qwerty-var | Turkish-QWERTY-PC | tr | Latn | 204 | 5 | 53 (0) | 8 (2) | tur_Latn |  |
| tr-t-k0-osx-qwerty | Turkish-QWERTY | tr | Latn | 219 | 5 | 53 (0) | 8 (2) | tur_Latn |  |
| tr-t-k0-osx | Turkish | tr | Latn | 245 | 5 | 53 (0) | 8 (1) | tur_Latn |  |
| ug-t-k0-osx | Uyghur | ug | Arab | 177 | 1 | 10 (0) | 7 (2) | uig_Arab |  |
| uk-t-k0-osx | Ukrainian | uk | Cyrl | 254 | 0 | 0 (0) | 10 (0) | ukr_Cyrl |  |
| ur-t-k0-osx | Urdu | ur | Arab | 135 | 0 | 0 (0) | 8 (3) | urd_Arab |  |
| uz-Arab-t-k0-osx | Afghan Uzbek | uz | Arab | 174 | 0 | 0 (0) | 6 (2) | - |  |
| vi-t-k0-osx | Vietnamese | vi | Latn | 320 | 0 | 144 (0) | 9 (2) | vie_Latn |  |
