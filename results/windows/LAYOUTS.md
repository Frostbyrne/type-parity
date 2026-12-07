# windows layouts (CLDR 43)

Parsed 208 layout files from `data/cldr43/keyboards/windows/`. `lang`/`script` come from the locale (script = explicit subtag, else langcodes likely-subtags). `FLORES matches` = texts for which the layout counts as native (language equal to the text's language or its ISO 639 macrolanguage, and same script).

Columns: producible = distinct producible strings (after NFD); dead = deadkey outputs only reachable via transforms; transforms = simple transforms parsed (unresolved = `from` not decomposable into key outputs); skipped keyMaps = Cmd/bare-Ctrl layers ignored.

| file | name | lang | script | producible | dead | transforms (unresolved) | keyMaps (skipped) | FLORES matches | issues |
|---|---|---|---|---|---|---|---|---|---|
| ar-t-k0-windows-102key | Arabic (102) | ar | Arab | 102 | 0 | 0 (0) | 5 (2) | acm_Arab, acq_Arab, aeb_Arab, ajp_Arab, apc_Arab, arb_Arab, ars_Arab, ary_Arab, arz_Arab |  |
| ar-t-k0-windows-azerty | Arabic (102) AZERTY | ar | Arab | 101 | 0 | 0 (0) | 5 (2) | acm_Arab, acq_Arab, aeb_Arab, ajp_Arab, apc_Arab, arb_Arab, ars_Arab, ary_Arab, arz_Arab |  |
| ar-t-k0-windows | Arabic (101) | ar | Arab | 95 | 0 | 0 (0) | 4 (2) | acm_Arab, acq_Arab, aeb_Arab, ajp_Arab, apc_Arab, arb_Arab, ars_Arab, ary_Arab, arz_Arab |  |
| as-t-k0-windows | Assamese - INSCRIPT | as | Beng | 86 | 0 | 0 (0) | 3 (1) | asm_Beng |  |
| az-Cyrl-t-k0-windows | Azeri Cyrillic | az | Cyrl | 98 | 0 | 0 (0) | 6 (1) | - |  |
| az-t-k0-windows-extended | Azerbaijani (Standard) | az | Latn | 95 | 0 | 0 (0) | 5 (0) | azj_Latn |  |
| az-t-k0-windows | Azeri Latin | az | Latn | 97 | 0 | 0 (0) | 6 (1) | azj_Latn |  |
| ba-t-k0-windows | Bashkir | ba | Cyrl | 96 | 0 | 0 (0) | 6 (1) | bak_Cyrl |  |
| be-t-k0-windows | Belarusian | be | Cyrl | 94 | 0 | 0 (0) | 5 (1) | bel_Cyrl |  |
| bg-Latn-t-k0-windows | Bulgarian (Latin) | bg | Latn | 95 | 0 | 0 (0) | 5 (1) | - |  |
| bg-t-k0-windows-legacy | Bulgarian (Typewriter) | bg | Cyrl | 97 | 0 | 0 (0) | 5 (1) | bul_Cyrl |  |
| bg-t-k0-windows-qwerty-legacy | Bulgarian (Phonetic Traditional) | bg | Cyrl | 99 | 0 | 0 (0) | 5 (0) | bul_Cyrl |  |
| bg-t-k0-windows-qwerty | Bulgarian (Phonetic) | bg | Cyrl | 97 | 0 | 0 (0) | 4 (0) | bul_Cyrl |  |
| bg-t-k0-windows | Bulgarian | bg | Cyrl | 98 | 0 | 0 (0) | 5 (1) | bul_Cyrl |  |
| bm-t-k0-windows | N’Ko | bm | Nkoo (base layer; likely-subtags said Latn) | 85 | 0 | 0 (0) | 3 (1) | - |  |
| bn-t-k0-windows-legacy | Bengali - INSCRIPT (Legacy) | bn | Beng | 82 | 0 | 0 (0) | 3 (1) | ben_Beng |  |
| bn-t-k0-windows-qwerty | Bengali | bn | Beng | 111 | 0 | 0 (0) | 5 (1) | ben_Beng |  |
| bn-t-k0-windows | Bengali - INSCRIPT | bn | Beng | 87 | 0 | 0 (0) | 3 (1) | ben_Beng |  |
| bo-t-k0-windows-extended | Tibetan (PRC) - Updated | bo | Tibt | 196 | 0 | 54 (0) | 4 (0) | bod_Tibt |  |
| bo-t-k0-windows | Tibetan (PRC) | bo | Tibt | 195 | 0 | 54 (0) | 4 (0) | bod_Tibt |  |
| bs-Cyrl-t-k0-windows | Bosnian (Cyrillic) | bs | Cyrl | 112 | 1 | 5 (0) | 6 (1) | - |  |
| bug-t-k0-windows | Buginese | bug | Bugi (base layer; likely-subtags said Latn) | 72 | 0 | 0 (0) | 3 (1) | - |  |
| chr-t-k0-windows-phonetic | Cherokee Phonetic | chr | Cher | 126 | 30 | 206 (0) | 3 (1) | - |  |
| chr-t-k0-windows | Cherokee Nation | chr | Cher | 183 | 0 | 0 (0) | 6 (0) | - |  |
| ckb-t-k0-windows | Central Kurdish | ckb | Arab | 94 | 0 | 0 (0) | 4 (2) | ckb_Arab |  |
| cs-t-k0-windows-extended | Czech Programmers | cs | Latn | 177 | 6 | 78 (0) | 7 (1) | ces_Latn |  |
| cs-t-k0-windows-qwerty | Czech (QWERTY) | cs | Latn | 178 | 6 | 78 (0) | 7 (1) | ces_Latn |  |
| cs-t-k0-windows | Czech | cs | Latn | 230 | 11 | 127 (0) | 6 (1) | ces_Latn |  |
| da-t-k0-windows | Danish | da | Latn | 158 | 5 | 54 (0) | 6 (1) | dan_Latn |  |
| de-BE-t-k0-windows-var | Belgian (Period) | de | Latn | 154 | 5 | 54 (0) | 7 (1) | deu_Latn |  |
| de-BE-t-k0-windows | Belgian (Comma) | de | Latn | 154 | 5 | 54 (0) | 7 (1) | deu_Latn |  |
| de-CH-t-k0-windows | Swiss German | de | Latn | 154 | 5 | 54 (0) | 6 (1) | deu_Latn |  |
| de-t-k0-windows-extended | German (IBM) | de | Latn | 142 | 3 | 35 (0) | 7 (1) | deu_Latn |  |
| de-t-k0-windows | German | de | Latn | 142 | 3 | 35 (0) | 7 (1) | deu_Latn |  |
| dsb-t-k0-windows-extended | Sorbian Extended | dsb | Latn | 179 | 4 | 69 (0) | 6 (1) | - |  |
| dsb-t-k0-windows-legacy | Sorbian Standard (Legacy) | dsb | Latn | 181 | 4 | 71 (0) | 6 (1) | - |  |
| dsb-t-k0-windows | Sorbian Standard | dsb | Latn | 143 | 3 | 37 (0) | 6 (1) | - |  |
| dv-t-k0-windows-legacy | Divehi Typewriter | dv | Thaa | 102 | 0 | 0 (0) | 4 (1) | - |  |
| dv-t-k0-windows | Divehi Phonetic | dv | Thaa | 101 | 0 | 0 (0) | 4 (1) | - |  |
| dyu-t-k0-windows | N’Ko | dyu | Nkoo (base layer; likely-subtags said Latn) | 85 | 0 | 0 (0) | 4 (1) | - |  |
| dz-t-k0-windows | Dzongkha | dz | Tibt | 182 | 0 | 0 (0) | 4 (0) | dzo_Tibt |  |
| el-Latn-t-k0-windows-el220 | Greek (220) Latin | el | Latn | 109 | 3 | 3 (0) | 6 (1) | - |  |
| el-Latn-t-k0-windows-el319 | Greek (319) Latin | el | Latn | 147 | 5 | 54 (0) | 6 (1) | - |  |
| el-Latn-t-k0-windows | Greek Latin | el | Latn | 187 | 5 | 57 (0) | 7 (1) | - |  |
| el-POLYTON-t-k0-windows | Greek Polytonic | el | Grek | 348 | 26 | 286 (0) | 7 (1) | ell_Grek |  |
| el-t-k0-windows-el220 | Greek (220) | el | Grek | 128 | 3 | 23 (0) | 6 (1) | ell_Grek |  |
| el-t-k0-windows-el319 | Greek (319) | el | Grek | 119 | 3 | 23 (0) | 6 (1) | ell_Grek |  |
| el-t-k0-windows | Greek | el | Grek | 132 | 3 | 23 (0) | 6 (1) | ell_Grek |  |
| en-GB-t-k0-windows-extended | United Kingdom Extended | en | Latn | 165 | 5 | 67 (0) | 7 (1) | eng_Latn |  |
| en-GB-t-k0-windows | United Kingdom | en | Latn | 109 | 0 | 0 (0) | 7 (1) | eng_Latn |  |
| en-IN-t-k0-windows | English (India) | en | Latn | 177 | 8 | 77 (0) | 8 (2) | eng_Latn |  |
| en-t-k0-windows-dvorak | United States-Dvorak | en | Latn | 95 | 0 | 0 (0) | 5 (1) | eng_Latn |  |
| en-t-k0-windows-dvorakl | United States-Dvorak for left hand | en | Latn | 95 | 0 | 0 (0) | 5 (1) | eng_Latn |  |
| en-t-k0-windows-dvorakr | United States-Dvorak for right hand | en | Latn | 95 | 0 | 0 (0) | 5 (1) | eng_Latn |  |
| en-t-k0-windows-extended | United States-International | en | Latn | 186 | 5 | 56 (0) | 7 (1) | eng_Latn |  |
| en-t-k0-windows-var | US English Table for IBM Arabic 238_L | en | Latn | 95 | 0 | 0 (0) | 5 (1) | eng_Latn |  |
| en-t-k0-windows | US | en | Latn | 95 | 0 | 0 (0) | 5 (1) | eng_Latn |  |
| es-419-t-k0-windows | Latin American | es | Latn | 146 | 4 | 47 (0) | 6 (1) | spa_Latn |  |
| es-t-k0-windows-extended | Spanish Variation | es | Latn | 161 | 5 | 53 (0) | 6 (1) | spa_Latn |  |
| es-t-k0-windows | Spanish | es | Latn | 155 | 5 | 54 (0) | 6 (1) | spa_Latn |  |
| et-t-k0-windows | Estonian | et | Latn | 146 | 5 | 43 (0) | 7 (1) | est_Latn |  |
| fa-t-k0-windows-extended | Persian (Standard) | fa | Arab | 93 | 0 | 0 (0) | 4 (2) | pes_Arab, prs_Arab |  |
| fa-t-k0-windows | Persian | fa | Arab | 95 | 0 | 0 (0) | 4 (2) | pes_Arab, prs_Arab |  |
| fi-t-k0-windows-extended | Finnish with Sami | fi | Latn | 227 | 5 | 99 (0) | 7 (1) | fin_Latn |  |
| fi-t-k0-windows | Finnish | fi | Latn | 154 | 5 | 54 (0) | 6 (1) | fin_Latn |  |
| fo-t-k0-windows | Faeroese | fo | Latn | 160 | 5 | 54 (0) | 6 (1) | fao_Latn |  |
| fr-BE-t-k0-windows-var | Belgian (Period) | fr | Latn | 154 | 5 | 54 (0) | 7 (1) | fra_Latn |  |
| fr-BE-t-k0-windows | Belgian French | fr | Latn | 154 | 5 | 54 (0) | 7 (1) | fra_Latn |  |
| fr-CA-t-k0-windows-legacy | Canadian French (Legacy) | fr | Latn | 182 | 5 | 56 (0) | 7 (1) | fra_Latn |  |
| fr-CA-t-k0-windows-var | Canadian French | fr | Latn | 162 | 5 | 50 (0) | 6 (1) | fra_Latn |  |
| fr-CA-t-k0-windows | Canadian Multilingual Standard | fr | Latn | 163 | 4 | 60 (0) | 6 (1) | fra_Latn |  |
| fr-CH-t-k0-windows | Swiss French | fr | Latn | 153 | 5 | 54 (0) | 6 (1) | fra_Latn |  |
| fr-t-k0-windows | French | fr | Latn | 142 | 4 | 41 (0) | 6 (1) | fra_Latn |  |
| ga-Ogam-t-k0-windows | Ogham | ga | Ogam | 30 | 0 | 0 (0) | 2 (0) | - |  |
| ga-t-k0-windows | Irish | ga | Latn | 122 | 2 | 24 (0) | 7 (1) | gle_Latn |  |
| gd-t-k0-windows | Scottish Gaelic | gd | Latn | 121 | 2 | 24 (0) | 7 (1) | gla_Latn |  |
| gn-t-k0-windows | Guarani | gn | Latn | 160 | 5 | 60 (0) | 7 (1) | grn_Latn |  |
| got-t-k0-windows | Gothic | got | Goth | 69 | 0 | 0 (0) | 2 (0) | - |  |
| gu-t-k0-windows | Gujarati | gu | Gujr | 102 | 0 | 0 (0) | 6 (2) | guj_Gujr |  |
| ha-t-k0-windows | Hausa | ha | Latn | 108 | 0 | 0 (0) | 7 (1) | hau_Latn |  |
| haw-t-k0-windows | Hawaiian | haw | Latn | 106 | 0 | 0 (0) | 7 (1) | - |  |
| he-t-k0-windows-extended | Hebrew (Standard) | he | Hebr | 137 | 0 | 0 (0) | 7 (1) | heb_Hebr |  |
| he-t-k0-windows | Hebrew | he | Hebr | 115 | 0 | 0 (0) | 7 (2) | heb_Hebr |  |
| hi-t-k0-windows-legacy | Hindi Traditional | hi | Deva | 127 | 0 | 0 (0) | 6 (2) | hin_Deva |  |
| hi-t-k0-windows | Devanagari - INSCRIPT | hi | Deva | 126 | 0 | 0 (0) | 6 (2) | hin_Deva |  |
| hu-t-k0-windows-101key | Hungarian 101-key | hu | Latn | 132 | 0 | 0 (0) | 6 (1) | hun_Latn |  |
| hu-t-k0-windows | Hungarian | hu | Latn | 188 | 10 | 84 (0) | 6 (1) | hun_Latn |  |
| hy-AREVMDA-t-k0-windows | Armenian Western (Legacy) | hyw | Armn (base layer; likely-subtags said Latn) | 95 | 0 | 0 (0) | 5 (1) | - |  |
| hy-t-k0-windows-legacy | Armenian Eastern (Legacy) | hy | Armn | 95 | 0 | 0 (0) | 5 (1) | hye_Armn |  |
| hy-t-k0-windows-phonetic | Armenian Phonetic | hy | Armn | 129 | 0 | 0 (0) | 7 (1) | hye_Armn |  |
| hy-t-k0-windows | Armenian Typewriter | hy | Armn | 132 | 0 | 0 (0) | 6 (0) | hye_Armn |  |
| ig-t-k0-windows | Igbo | ig | Latn | 169 | 3 | 39 (0) | 7 (1) | ibo_Latn |  |
| is-t-k0-windows | Icelandic | is | Latn | 151 | 5 | 50 (0) | 6 (1) | isl_Latn |  |
| it-t-k0-windows-var | Italian (142) | it | Latn | 106 | 0 | 0 (0) | 6 (1) | ita_Latn |  |
| it-t-k0-windows | Italian | it | Latn | 104 | 0 | 0 (0) | 7 (1) | ita_Latn |  |
| iu-t-k0-windows-var | Inuktitut - Latin | iu | Cans | 216 | 0 | 0 (0) | 7 (1) | - |  |
| iu-t-k0-windows | Inuktitut - Naqittaut | iu | Cans | 223 | 0 | 38 (0) | 7 (1) | - |  |
| ja-t-k0-windows | Japanese | ja | Jpan | 95 | 0 | 0 (0) | 5 (1) | jpn_Jpan |  |
| jv-t-k0-windows | Javanese | jv | Other:JAVANESE (base layer; likely-subtags said Latn) | 129 | 0 | 0 (0) | 5 (1) | - |  |
| ka-t-k0-windows-legacy-var | Georgian (Old Alphabets) | ka | Geor | 129 | 0 | 0 (0) | 7 (1) | kat_Geor |  |
| ka-t-k0-windows-legacy | Georgian (Legacy) | ka | Geor | 68 | 0 | 0 (0) | 4 (1) | kat_Geor |  |
| ka-t-k0-windows-qwerty | Georgian (QWERTY) | ka | Geor | 99 | 0 | 0 (0) | 4 (1) | kat_Geor |  |
| ka-t-k0-windows-var | Georgian (Ergonomic) | ka | Geor | 104 | 0 | 0 (0) | 5 (1) | kat_Geor |  |
| ka-t-k0-windows | Georgian (MES) | ka | Geor | 119 | 0 | 0 (0) | 4 (1) | kat_Geor |  |
| khb-Tale-t-k0-windows | Tai Le | khb | Tale | 77 | 0 | 0 (0) | 3 (0) | - |  |
| khb-t-k0-windows | New Tai Lue | khb | Talu | 115 | 0 | 0 (0) | 3 (0) | - |  |
| kk-t-k0-windows | Kazakh | kk | Cyrl | 96 | 0 | 0 (0) | 5 (1) | kaz_Cyrl |  |
| kl-t-k0-windows | Greenlandic | kl | Latn | 209 | 5 | 99 (0) | 7 (1) | - |  |
| km-t-k0-windows-extended | Khmer (NIDA) | km | Khmr | 123 | 0 | 0 (0) | 3 (0) | khm_Khmr |  |
| km-t-k0-windows | Khmer | km | Khmr | 181 | 0 | 0 (0) | 5 (1) | khm_Khmr |  |
| kn-t-k0-windows | Kannada | kn | Knda | 103 | 0 | 0 (0) | 6 (2) | kan_Knda |  |
| ko-t-k0-windows | Korean | ko | Kore | 95 | 0 | 0 (0) | 5 (1) | kor_Hang |  |
| ky-t-k0-windows | Kyrgyz Cyrillic | ky | Cyrl | 101 | 0 | 0 (0) | 7 (1) | kir_Cyrl |  |
| la-Ital-t-k0-windows | Old Italic | la | Ital | 39 | 0 | 0 (0) | 2 (0) | - |  |
| lb-t-k0-windows | Luxembourgish | lb | Latn | 153 | 5 | 54 (0) | 6 (1) | ltz_Latn |  |
| lis-t-k0-windows-extended | Lisu (Standard) | lis | Lisu | 90 | 0 | 0 (0) | 2 (0) | - |  |
| lis-t-k0-windows | Lisu (Basic) | lis | Lisu | 90 | 0 | 0 (0) | 2 (0) | - |  |
| lo-t-k0-windows | Lao | lo | Laoo | 106 | 0 | 0 (0) | 4 (1) | lao_Laoo |  |
| lt-t-k0-windows-lt1205 | Lithuanian IBM | lt | Latn | 100 | 0 | 0 (0) | 6 (1) | lit_Latn |  |
| lt-t-k0-windows-lt1582 | Lithuanian Standard | lt | Latn | 120 | 0 | 0 (0) | 6 (1) | lit_Latn |  |
| lt-t-k0-windows | Lithuanian | lt | Latn | 114 | 0 | 0 (0) | 7 (1) | lit_Latn |  |
| lv-t-k0-windows-extended | Latvian (Standard) | lv | Latn | 135 | 4 | 150 (0) | 7 (1) | ltg_Latn, lvs_Latn |  |
| lv-t-k0-windows-qwerty | Latvian (QWERTY) | lv | Latn | 160 | 4 | 31 (0) | 7 (1) | ltg_Latn, lvs_Latn |  |
| lv-t-k0-windows | Latvian | lv | Latn | 154 | 4 | 31 (0) | 7 (1) | ltg_Latn, lvs_Latn |  |
| man-t-k0-windows | N’Ko | man | Nkoo (base layer; likely-subtags said Latn) | 85 | 0 | 0 (0) | 4 (1) | - |  |
| mi-t-k0-windows | Maori | mi | Latn | 105 | 1 | 12 (0) | 5 (1) | mri_Latn |  |
| mk-t-k0-windows-legacy | Macedonian (FYROM) | mk | Cyrl | 108 | 0 | 0 (0) | 6 (1) | mkd_Cyrl |  |
| mk-t-k0-windows | Macedonian (FYROM) - Standard | mk | Cyrl | 113 | 0 | 0 (0) | 5 (0) | mkd_Cyrl |  |
| ml-t-k0-windows | Malayalam | ml | Mlym | 106 | 0 | 0 (0) | 5 (1) | mal_Mlym |  |
| mn-Mong-t-k0-windows-extended | Traditional Mongolian (Standard) | mn | Mong | 77 | 0 | 0 (0) | 3 (1) | - |  |
| mn-Mong-t-k0-windows | Mongolian (Mongolian Script) | mn | Mong | 78 | 0 | 0 (0) | 5 (1) | - |  |
| mn-Phag-t-k0-windows | Phags-pa | mn | Phag | 98 | 0 | 0 (0) | 7 (1) | - |  |
| mn-t-k0-windows | Mongolian Cyrillic | mn | Cyrl | 95 | 0 | 0 (0) | 5 (1) | khk_Cyrl |  |
| mr-t-k0-windows | Marathi | mr | Deva | 128 | 0 | 0 (0) | 6 (2) | mar_Deva |  |
| mt-t-k0-windows-101key | Maltese 47-Key | mt | Latn | 114 | 0 | 0 (0) | 6 (0) | mlt_Latn |  |
| mt-t-k0-windows | Maltese 48-Key | mt | Latn | 116 | 0 | 0 (0) | 7 (1) | mlt_Latn |  |
| my-t-k0-windows | Myanmar | my | Mymr | 176 | 0 | 0 (0) | 6 (0) | mya_Mymr |  |
| nb-t-k0-windows-extended | Norwegian with Sami | nb | Latn | 226 | 5 | 99 (0) | 7 (1) | nob_Latn |  |
| nb-t-k0-windows | Norwegian | nb | Latn | 157 | 5 | 54 (0) | 6 (1) | nob_Latn |  |
| ne-t-k0-windows | Nepali | ne | Deva | 109 | 0 | 0 (0) | 4 (1) | npi_Deva |  |
| nl-BE-t-k0-windows-var | Belgian (Period) | nl | Latn | 154 | 5 | 54 (0) | 7 (1) | nld_Latn |  |
| nl-BE-t-k0-windows | Belgian (Comma) | nl | Latn | 154 | 5 | 54 (0) | 7 (1) | nld_Latn |  |
| nl-t-k0-windows | Dutch | nl | Latn | 169 | 6 | 57 (0) | 6 (1) | nld_Latn |  |
| non-t-k0-windows | Futhark | non | Runr | 50 | 2 | 16 (0) | 4 (0) | - |  |
| nso-t-k0-windows | Sesotho sa Leboa | nso | Latn | 188 | 5 | 56 (0) | 7 (1) | nso_Latn |  |
| or-t-k0-windows | Odia | or | Orya | 107 | 0 | 0 (0) | 6 (2) | ory_Orya |  |
| pa-t-k0-windows | Punjabi | pa | Guru | 97 | 0 | 0 (0) | 6 (2) | pan_Guru |  |
| pl-t-k0-windows-extended | Polish (Programmers) | pl | Latn | 114 | 1 | 19 (0) | 7 (1) | pol_Latn |  |
| pl-t-k0-windows | Polish (214) | pl | Latn | 186 | 10 | 84 (0) | 6 (1) | pol_Latn |  |
| ps-t-k0-windows | Pashto (Afghanistan) | ps | Arab | 138 | 0 | 0 (0) | 3 (0) | pbt_Arab |  |
| pt-PT-t-k0-windows | Portuguese | pt | Latn | 155 | 5 | 54 (0) | 6 (1) | por_Latn |  |
| pt-t-k0-windows-var | Portuguese (Brazil ABNT2) | pt | Latn | 159 | 5 | 54 (0) | 6 (1) | por_Latn |  |
| pt-t-k0-windows | Portuguese (Brazil ABNT) | pt | Latn | 159 | 5 | 54 (0) | 6 (1) | por_Latn |  |
| ro-t-k0-windows-extended | Romanian (Programmers) | ro | Latn | 216 | 12 | 106 (0) | 7 (1) | ron_Latn |  |
| ro-t-k0-windows-legacy | Romanian (Legacy) | ro | Latn | 192 | 10 | 86 (0) | 7 (2) | ron_Latn |  |
| ro-t-k0-windows | Romanian (Standard) | ro | Latn | 216 | 12 | 106 (0) | 7 (1) | ron_Latn |  |
| ru-t-k0-windows-legacy | Russian (Typewriter) | ru | Cyrl | 96 | 0 | 0 (0) | 6 (1) | rus_Cyrl |  |
| ru-t-k0-windows-phonetic | Russian - Mnemonic | ru | Cyrl | 111 | 9 | 67 (0) | 6 (1) | rus_Cyrl |  |
| ru-t-k0-windows | Russian | ru | Cyrl | 96 | 0 | 0 (0) | 6 (1) | rus_Cyrl |  |
| sah-t-k0-windows | Sakha | sah | Cyrl | 96 | 0 | 0 (0) | 6 (1) | - |  |
| sat-t-k0-windows | Ol Chiki | sat | Olck | 51 | 0 | 0 (0) | 3 (1) | sat_Olck |  |
| se-FI-t-k0-windows | Sami Extended Finland-Sweden | se | Latn | 240 | 6 | 126 (0) | 7 (1) | - |  |
| se-SE-t-k0-windows | Sami Extended Finland-Sweden | se | Latn | 240 | 6 | 126 (0) | 7 (1) | - |  |
| se-t-k0-windows | Sami Extended Norway | se | Latn | 239 | 6 | 126 (0) | 7 (1) | - |  |
| si-t-k0-windows-legacy | Sinhala | si | Sinh | 118 | 0 | 0 (0) | 3 (0) | sin_Sinh |  |
| si-t-k0-windows | Sinhala - Wij 9 | si | Sinh | 197 | 0 | 0 (0) | 7 (1) | sin_Sinh |  |
| sk-t-k0-windows-qwerty | Slovak (QWERTY) | sk | Latn | 190 | 10 | 86 (0) | 6 (1) | slk_Latn |  |
| sk-t-k0-windows | Slovak | sk | Latn | 188 | 10 | 84 (0) | 6 (1) | slk_Latn |  |
| sl-t-k0-windows | Slovenian | sl | Latn | 188 | 10 | 84 (0) | 6 (1) | slv_Latn |  |
| so-Osma-t-k0-windows | Osmanya | so | Osma | 73 | 0 | 0 (0) | 5 (1) | - |  |
| sq-t-k0-windows | Albanian | sq | Latn | 189 | 10 | 86 (0) | 6 (1) | als_Latn |  |
| sr-Latn-t-k0-windows | Serbian (Latin) | sr | Latn | 189 | 11 | 89 (0) | 6 (1) | - |  |
| sr-t-k0-windows | Serbian (Cyrillic) | sr | Cyrl | 102 | 1 | 5 (0) | 6 (1) | srp_Cyrl |  |
| srb-t-k0-windows | Sora | srb | Geor (base layer; likely-subtags said Sora) | 68 | 0 | 0 (0) | 4 (2) | - |  |
| sv-t-k0-windows-extended | Swedish with Sami | sv | Latn | 227 | 5 | 99 (0) | 7 (1) | swe_Latn |  |
| sv-t-k0-windows | Swedish | sv | Latn | 154 | 5 | 54 (0) | 6 (1) | swe_Latn |  |
| syr-t-k0-windows-qwerty | Syriac Phonetic | syr | Syrc | 131 | 0 | 0 (0) | 4 (1) | - |  |
| syr-t-k0-windows | Syriac | syr | Syrc | 131 | 0 | 0 (0) | 4 (1) | - |  |
| ta-t-k0-windows | Tamil | ta | Taml | 88 | 0 | 0 (0) | 4 (1) | tam_Taml |  |
| te-t-k0-windows | Telugu | te | Telu | 103 | 0 | 0 (0) | 6 (2) | tel_Telu |  |
| tg-t-k0-windows | Tajik | tg | Cyrl | 95 | 0 | 0 (0) | 5 (1) | tgk_Cyrl |  |
| th-t-k0-windows-patta-var | Thai Pattachote (non-ShiftLock) | th | Thai | 93 | 0 | 0 (0) | 3 (1) | tha_Thai |  |
| th-t-k0-windows-patta | Thai Pattachote | th | Thai | 93 | 0 | 0 (0) | 3 (1) | tha_Thai |  |
| th-t-k0-windows-var | Thai Kedmanee (non-ShiftLock) | th | Thai | 95 | 0 | 0 (0) | 3 (1) | tha_Thai |  |
| th-t-k0-windows | Thai Kedmanee | th | Thai | 95 | 0 | 0 (0) | 3 (1) | tha_Thai |  |
| tk-t-k0-windows | Turkmen | tk | Latn | 97 | 0 | 0 (0) | 6 (1) | tuk_Latn |  |
| tmh-t-k0-windows-extended | Tifinagh (Extended) | tmh | Tfng (base layer; likely-subtags said Latn) | 109 | 0 | 0 (0) | 3 (0) | taq_Tfng |  |
| tmh-t-k0-windows | Tifinagh (Basic) | tmh | Tfng (base layer; likely-subtags said Latn) | 83 | 0 | 0 (0) | 3 (0) | taq_Tfng |  |
| tn-t-k0-windows | Setswana | tn | Latn | 188 | 5 | 56 (0) | 7 (1) | tsn_Latn |  |
| tr-t-k0-windows-legacy | Turkish F | tr | Latn | 185 | 5 | 60 (0) | 7 (1) | tur_Latn |  |
| tr-t-k0-windows | Turkish Q | tr | Latn | 158 | 5 | 59 (0) | 7 (1) | tur_Latn |  |
| tt-t-k0-windows-legacy | Tatar (Legacy) | tt | Cyrl | 120 | 0 | 0 (0) | 7 (1) | tat_Cyrl |  |
| tt-t-k0-windows | Tatar | tt | Cyrl | 118 | 0 | 0 (0) | 7 (1) | tat_Cyrl |  |
| tzm-t-k0-windows | Central Atlas Tamazight | tzm | Latn | 155 | 4 | 54 (0) | 6 (1) | - |  |
| ug-t-k0-windows-legacy | Uyghur (Legacy) | ug | Arab | 76 | 0 | 0 (0) | 2 (0) | uig_Arab |  |
| ug-t-k0-windows | Uyghur | ug | Arab | 76 | 0 | 0 (0) | 2 (0) | uig_Arab |  |
| uk-t-k0-windows-extended | Ukrainian (Enhanced) | uk | Cyrl | 97 | 0 | 0 (0) | 7 (1) | ukr_Cyrl |  |
| uk-t-k0-windows | Ukrainian | uk | Cyrl | 97 | 0 | 0 (0) | 7 (1) | ukr_Cyrl |  |
| ur-t-k0-windows | Urdu | ur | Arab | 95 | 0 | 0 (0) | 4 (2) | urd_Arab |  |
| uz-t-k0-windows | Uzbek Cyrillic | uz | Cyrl (base layer; likely-subtags said Latn) | 95 | 0 | 0 (0) | 5 (1) | - |  |
| vi-t-k0-windows | Vietnamese | vi | Latn | 115 | 0 | 0 (0) | 7 (1) | vie_Latn |  |
| wo-t-k0-windows | Wolof | wo | Latn | 139 | 4 | 41 (0) | 6 (1) | wol_Latn |  |
| yo-t-k0-windows | Yoruba | yo | Latn | 139 | 3 | 33 (0) | 7 (1) | yor_Latn |  |
| zh-HK-t-k0-windows | Chinese (Traditional, Hong Kong S.A.R.) - US | zh | Hant | 95 | 0 | 0 (0) | 5 (1) | yue_Hant, zho_Hant |  |
| zh-Hant-t-k0-windows | Chinese (Traditional) - US | zh | Hant | 95 | 0 | 0 (0) | 5 (1) | yue_Hant, zho_Hant |  |
| zh-MO-t-k0-windows | Chinese (Traditional, Macao S.A.R.) - US | zh | Hant | 95 | 0 | 0 (0) | 5 (1) | yue_Hant, zho_Hant |  |
| zh-SG-t-k0-windows | Chinese (Simplified, Singapore) - US | zh | Hans | 95 | 0 | 0 (0) | 5 (1) | zho_Hans |  |
| zh-t-k0-windows | Chinese (Simplified) - US | zh | Hans | 95 | 0 | 0 (0) | 5 (1) | zho_Hans |  |
