# android layouts (CLDR 43)

Parsed 174 layout files from `data/cldr43/keyboards/android/`. `lang`/`script` come from the locale (script = explicit subtag, else langcodes likely-subtags). `FLORES matches` = texts for which the layout counts as native (language equal to the text's language or its ISO 639 macrolanguage, and same script).

Columns: producible = distinct producible strings (after NFD); dead = deadkey outputs only reachable via transforms; transforms = simple transforms parsed (unresolved = `from` not decomposable into key outputs); skipped keyMaps = Cmd/bare-Ctrl layers ignored.

| file | name | lang | script | producible | dead | transforms (unresolved) | keyMaps (skipped) | FLORES matches | issues |
|---|---|---|---|---|---|---|---|---|---|
| af-t-k0-android-600dpi | Afrikaans (600dpi) | af | Latn | 244 | 0 | 0 (0) | 4 (0) | afr_Latn |  |
| af-t-k0-android-768dpi | Afrikaans (768dpi) | af | Latn | 243 | 0 | 0 (0) | 4 (0) | afr_Latn |  |
| af-t-k0-android | Afrikaans | af | Latn | 244 | 0 | 0 (0) | 4 (0) | afr_Latn |  |
| ar-t-k0-android-600dpi | Arabic (600dpi) | ar | Arab | 177 | 0 | 0 (0) | 3 (0) | acm_Arab, acq_Arab, aeb_Arab, ajp_Arab, apc_Arab, arb_Arab, ars_Arab, ary_Arab, arz_Arab |  |
| ar-t-k0-android-768dpi | Arabic (768dpi) | ar | Arab | 163 | 0 | 0 (0) | 3 (0) | acm_Arab, acq_Arab, aeb_Arab, ajp_Arab, apc_Arab, arb_Arab, ars_Arab, ary_Arab, arz_Arab |  |
| ar-t-k0-android | Arabic | ar | Arab | 176 | 0 | 0 (0) | 3 (0) | acm_Arab, acq_Arab, aeb_Arab, ajp_Arab, apc_Arab, arb_Arab, ars_Arab, ary_Arab, arz_Arab |  |
| be-t-k0-android-600dpi | Belarusian (600dpi) | be | Cyrl | 178 | 0 | 0 (0) | 4 (0) | bel_Cyrl |  |
| be-t-k0-android-768dpi | Belarusian (768dpi) | be | Cyrl | 177 | 0 | 0 (0) | 4 (0) | bel_Cyrl |  |
| be-t-k0-android | Belarusian | be | Cyrl | 178 | 0 | 0 (0) | 4 (0) | bel_Cyrl |  |
| bg-t-k0-android-600dpi | Bulgarian (600dpi) | bg | Cyrl | 174 | 0 | 0 (0) | 4 (0) | bul_Cyrl |  |
| bg-t-k0-android-768dpi | Bulgarian (768dpi) | bg | Cyrl | 173 | 0 | 0 (0) | 4 (0) | bul_Cyrl |  |
| bg-t-k0-android-var-600dpi | Bulgarian (600dpi) | bg | Cyrl | 176 | 0 | 0 (0) | 4 (0) | bul_Cyrl |  |
| bg-t-k0-android-var-768dpi | Bulgarian (768dpi) | bg | Cyrl | 175 | 0 | 0 (0) | 4 (0) | bul_Cyrl |  |
| bg-t-k0-android-var | Bulgarian | bg | Cyrl | 176 | 0 | 0 (0) | 4 (0) | bul_Cyrl |  |
| bg-t-k0-android | Bulgarian | bg | Cyrl | 174 | 0 | 0 (0) | 4 (0) | bul_Cyrl |  |
| ca-t-k0-android-600dpi | Catalan (600dpi) | ca | Latn | 249 | 0 | 0 (0) | 4 (0) | cat_Latn |  |
| ca-t-k0-android-768dpi | Catalan (768dpi) | ca | Latn | 249 | 0 | 0 (0) | 4 (0) | cat_Latn |  |
| ca-t-k0-android | Catalan | ca | Latn | 249 | 0 | 0 (0) | 4 (0) | cat_Latn |  |
| cs-t-k0-android-600dpi | Czech (600dpi) | cs | Latn | 270 | 0 | 0 (0) | 4 (0) | ces_Latn |  |
| cs-t-k0-android-768dpi | Czech (768dpi) | cs | Latn | 269 | 0 | 0 (0) | 4 (0) | ces_Latn |  |
| cs-t-k0-android | Czech | cs | Latn | 270 | 0 | 0 (0) | 4 (0) | ces_Latn |  |
| da-t-k0-android-600dpi | Danish (600dpi) | da | Latn | 232 | 0 | 0 (0) | 4 (0) | dan_Latn |  |
| da-t-k0-android-768dpi | Danish (768dpi) | da | Latn | 231 | 0 | 0 (0) | 4 (0) | dan_Latn |  |
| da-t-k0-android | Danish | da | Latn | 232 | 0 | 0 (0) | 4 (0) | dan_Latn |  |
| de-t-k0-android-600dpi | German (600dpi) | de | Latn | 226 | 0 | 0 (0) | 4 (0) | deu_Latn |  |
| de-t-k0-android-768dpi | German (768dpi) | de | Latn | 225 | 0 | 0 (0) | 4 (0) | deu_Latn |  |
| de-t-k0-android-qwerty-600dpi | German (600dpi) | de | Latn | 226 | 0 | 0 (0) | 4 (0) | deu_Latn |  |
| de-t-k0-android-qwerty-768dpi | German (768dpi) | de | Latn | 225 | 0 | 0 (0) | 4 (0) | deu_Latn |  |
| de-t-k0-android-qwerty | German | de | Latn | 226 | 0 | 0 (0) | 4 (0) | deu_Latn |  |
| de-t-k0-android | German | de | Latn | 226 | 0 | 0 (0) | 4 (0) | deu_Latn |  |
| el-t-k0-android-600dpi | Greek (600dpi) | el | Grek | 181 | 0 | 0 (0) | 4 (0) | ell_Grek |  |
| el-t-k0-android-768dpi | Greek (768dpi) | el | Grek | 180 | 0 | 0 (0) | 4 (0) | ell_Grek |  |
| el-t-k0-android | Greek | el | Grek | 181 | 0 | 0 (0) | 4 (0) | ell_Grek |  |
| en-GB-t-k0-android-600dpi | English Great Britain (600dpi) | en | Latn | 232 | 0 | 0 (0) | 4 (0) | eng_Latn |  |
| en-GB-t-k0-android-768dpi | English Great Britain (768dpi) | en | Latn | 231 | 0 | 0 (0) | 4 (0) | eng_Latn |  |
| en-GB-t-k0-android | English Great Britain | en | Latn | 232 | 0 | 0 (0) | 4 (0) | eng_Latn |  |
| en-t-k0-android-600dpi | English United States (600dpi) | en | Latn | 232 | 0 | 0 (0) | 4 (0) | eng_Latn |  |
| en-t-k0-android-768dpi | English United States (768dpi) | en | Latn | 231 | 0 | 0 (0) | 4 (0) | eng_Latn |  |
| en-t-k0-android | English United States | en | Latn | 232 | 0 | 0 (0) | 4 (0) | eng_Latn |  |
| eo-t-k0-android-600dpi | Esperanto (600dpi) | eo | Latn | 356 | 0 | 0 (0) | 4 (0) | epo_Latn |  |
| eo-t-k0-android-768dpi | Esperanto (768dpi) | eo | Latn | 355 | 0 | 0 (0) | 4 (0) | epo_Latn |  |
| eo-t-k0-android | Esperanto | eo | Latn | 356 | 0 | 0 (0) | 4 (0) | epo_Latn |  |
| es-US-t-k0-android-600dpi | Spanish United States (600dpi) | es | Latn | 245 | 0 | 0 (0) | 4 (0) | spa_Latn |  |
| es-US-t-k0-android-768dpi | Spanish United States (768dpi) | es | Latn | 245 | 0 | 0 (0) | 4 (0) | spa_Latn |  |
| es-US-t-k0-android | Spanish United States | es | Latn | 245 | 0 | 0 (0) | 4 (0) | spa_Latn |  |
| es-t-k0-android-600dpi | Spanish (600dpi) | es | Latn | 245 | 0 | 0 (0) | 4 (0) | spa_Latn |  |
| es-t-k0-android-768dpi | Spanish (768dpi) | es | Latn | 245 | 0 | 0 (0) | 4 (0) | spa_Latn |  |
| es-t-k0-android | Spanish | es | Latn | 245 | 0 | 0 (0) | 4 (0) | spa_Latn |  |
| et-t-k0-android-600dpi | Estonian (600dpi) | et | Latn | 299 | 0 | 0 (0) | 4 (0) | est_Latn |  |
| et-t-k0-android-768dpi | Estonian (768dpi) | et | Latn | 298 | 0 | 0 (0) | 4 (0) | est_Latn |  |
| et-t-k0-android | Estonian | et | Latn | 299 | 0 | 0 (0) | 4 (0) | est_Latn |  |
| fa-t-k0-android-600dpi | Persian (600dpi) | fa | Arab | 163 | 0 | 0 (0) | 3 (0) | pes_Arab, prs_Arab |  |
| fa-t-k0-android-768dpi | Persian (768dpi) | fa | Arab | 167 | 0 | 0 (0) | 3 (0) | pes_Arab, prs_Arab |  |
| fa-t-k0-android | Persian | fa | Arab | 179 | 0 | 0 (0) | 3 (0) | pes_Arab, prs_Arab |  |
| fi-t-k0-android-600dpi | Finnish (600dpi) | fi | Latn | 210 | 0 | 0 (0) | 4 (0) | fin_Latn |  |
| fi-t-k0-android-768dpi | Finnish (768dpi) | fi | Latn | 209 | 0 | 0 (0) | 4 (0) | fin_Latn |  |
| fi-t-k0-android | Finnish | fi | Latn | 210 | 0 | 0 (0) | 4 (0) | fin_Latn |  |
| fil-t-k0-android-600dpi | Filipino (600dpi) | fil | Latn | 164 | 0 | 0 (0) | 4 (0) | tgl_Latn |  |
| fil-t-k0-android-768dpi | Filipino (768dpi) | fil | Latn | 163 | 0 | 0 (0) | 4 (0) | tgl_Latn |  |
| fil-t-k0-android | Filipino | fil | Latn | 164 | 0 | 0 (0) | 4 (0) | tgl_Latn |  |
| fr-CA-t-k0-android-600dpi | French Canada (600dpi) | fr | Latn | 242 | 0 | 0 (0) | 4 (0) | fra_Latn |  |
| fr-CA-t-k0-android-768dpi | French Canada (768dpi) | fr | Latn | 241 | 0 | 0 (0) | 4 (0) | fra_Latn |  |
| fr-CA-t-k0-android | French Canada | fr | Latn | 242 | 0 | 0 (0) | 4 (0) | fra_Latn |  |
| fr-t-k0-android-600dpi | French (600dpi) | fr | Latn | 242 | 0 | 0 (0) | 4 (0) | fra_Latn |  |
| fr-t-k0-android-768dpi | French (768dpi) | fr | Latn | 241 | 0 | 0 (0) | 4 (0) | fra_Latn |  |
| fr-t-k0-android-qwertz-600dpi | French (QWERTZ) (600dpi) | fr | Latn | 242 | 0 | 0 (0) | 4 (0) | fra_Latn |  |
| fr-t-k0-android-qwertz-768dpi | French (QWERTZ) (768dpi) | fr | Latn | 241 | 0 | 0 (0) | 4 (0) | fra_Latn |  |
| fr-t-k0-android-qwertz | French (QWERTZ) | fr | Latn | 242 | 0 | 0 (0) | 4 (0) | fra_Latn |  |
| fr-t-k0-android | French | fr | Latn | 242 | 0 | 0 (0) | 4 (0) | fra_Latn |  |
| he-t-k0-android-600dpi | Hebrew (600dpi) | he | Hebr | 145 | 0 | 0 (0) | 3 (0) | heb_Hebr |  |
| he-t-k0-android-768dpi | Hebrew (768dpi) | he | Hebr | 145 | 0 | 0 (0) | 3 (0) | heb_Hebr |  |
| he-t-k0-android | Hebrew | he | Hebr | 145 | 0 | 0 (0) | 3 (0) | heb_Hebr |  |
| hi-t-k0-android-600dpi | Hindi (600dpi) | hi | Deva | 165 | 0 | 0 (0) | 3 (0) | hin_Deva |  |
| hi-t-k0-android-768dpi | Hindi (768dpi) | hi | Deva | 163 | 0 | 0 (0) | 3 (0) | hin_Deva |  |
| hi-t-k0-android | Hindi | hi | Deva | 164 | 0 | 0 (0) | 3 (0) | hin_Deva |  |
| hr-t-k0-android-600dpi | Croatian (600dpi) | hr | Latn | 188 | 0 | 0 (0) | 4 (0) | hrv_Latn |  |
| hr-t-k0-android-768dpi | Croatian (768dpi) | hr | Latn | 187 | 0 | 0 (0) | 4 (0) | hrv_Latn |  |
| hr-t-k0-android | Croatian | hr | Latn | 188 | 0 | 0 (0) | 4 (0) | hrv_Latn |  |
| hu-t-k0-android-600dpi | Hungarian (600dpi) | hu | Latn | 236 | 0 | 0 (0) | 4 (0) | hun_Latn |  |
| hu-t-k0-android-768dpi | Hungarian (768dpi) | hu | Latn | 235 | 0 | 0 (0) | 4 (0) | hun_Latn |  |
| hu-t-k0-android | Hungarian | hu | Latn | 236 | 0 | 0 (0) | 4 (0) | hun_Latn |  |
| hy-t-k0-android-600dpi | Armenian (600dpi) | hy | Armn | 198 | 0 | 0 (0) | 4 (0) | hye_Armn |  |
| hy-t-k0-android-768dpi | Armenian (768dpi) | hy | Armn | 192 | 0 | 0 (0) | 4 (0) | hye_Armn |  |
| hy-t-k0-android | Armenian | hy | Armn | 198 | 0 | 0 (0) | 4 (0) | hye_Armn |  |
| id-t-k0-android-600dpi | Indonesian (600dpi) | id | Latn | 164 | 0 | 0 (0) | 4 (0) | ind_Latn |  |
| id-t-k0-android-768dpi | Indonesian (768dpi) | id | Latn | 163 | 0 | 0 (0) | 4 (0) | ind_Latn |  |
| id-t-k0-android | Indonesian | id | Latn | 164 | 0 | 0 (0) | 4 (0) | ind_Latn |  |
| is-t-k0-android-600dpi | Icelandic (600dpi) | is | Latn | 240 | 0 | 0 (0) | 4 (0) | isl_Latn |  |
| is-t-k0-android-768dpi | Icelandic (768dpi) | is | Latn | 239 | 0 | 0 (0) | 4 (0) | isl_Latn |  |
| is-t-k0-android | Icelandic | is | Latn | 240 | 0 | 0 (0) | 4 (0) | isl_Latn |  |
| it-t-k0-android-600dpi | Italian (600dpi) | it | Latn | 234 | 0 | 0 (0) | 4 (0) | ita_Latn |  |
| it-t-k0-android-768dpi | Italian (768dpi) | it | Latn | 233 | 0 | 0 (0) | 4 (0) | ita_Latn |  |
| it-t-k0-android | Italian | it | Latn | 234 | 0 | 0 (0) | 4 (0) | ita_Latn |  |
| ka-t-k0-android-600dpi | Georgian (600dpi) | ka | Geor | 149 | 0 | 0 (0) | 3 (0) | kat_Geor |  |
| ka-t-k0-android-768dpi | Georgian (768dpi) | ka | Geor | 148 | 0 | 0 (0) | 3 (0) | kat_Geor |  |
| ka-t-k0-android | Georgian | ka | Geor | 149 | 0 | 0 (0) | 3 (0) | kat_Geor |  |
| km-t-k0-android-600dpi | Khmer (600dpi) | km | Khmr | 177 | 0 | 0 (0) | 3 (0) | khm_Khmr |  |
| km-t-k0-android-768dpi | Khmer (768dpi) | km | Khmr | 176 | 0 | 0 (0) | 3 (0) | khm_Khmr |  |
| km-t-k0-android | Khmer | km | Khmr | 177 | 0 | 0 (0) | 3 (0) | khm_Khmr |  |
| ky-t-k0-android-600dpi | Kirghiz (600dpi) | ky | Cyrl | 184 | 0 | 0 (0) | 4 (0) | kir_Cyrl |  |
| ky-t-k0-android-768dpi | Kirghiz (768dpi) | ky | Cyrl | 183 | 0 | 0 (0) | 4 (0) | kir_Cyrl |  |
| ky-t-k0-android | Kirghiz | ky | Cyrl | 184 | 0 | 0 (0) | 4 (0) | kir_Cyrl |  |
| lo-t-k0-android-600dpi | Lao (600dpi) | lo | Laoo | 168 | 0 | 0 (0) | 3 (0) | lao_Laoo |  |
| lo-t-k0-android-768dpi | Lao (768dpi) | lo | Laoo | 167 | 0 | 0 (0) | 3 (0) | lao_Laoo |  |
| lo-t-k0-android | Lao | lo | Laoo | 168 | 0 | 0 (0) | 3 (0) | lao_Laoo |  |
| lt-t-k0-android-600dpi | Lithuanian (600dpi) | lt | Latn | 299 | 0 | 0 (0) | 4 (0) | lit_Latn |  |
| lt-t-k0-android-768dpi | Lithuanian (768dpi) | lt | Latn | 298 | 0 | 0 (0) | 4 (0) | lit_Latn |  |
| lt-t-k0-android | Lithuanian | lt | Latn | 299 | 0 | 0 (0) | 4 (0) | lit_Latn |  |
| lv-t-k0-android-600dpi | Latvian (600dpi) | lv | Latn | 299 | 0 | 0 (0) | 4 (0) | ltg_Latn, lvs_Latn |  |
| lv-t-k0-android-768dpi | Latvian (768dpi) | lv | Latn | 298 | 0 | 0 (0) | 4 (0) | ltg_Latn, lvs_Latn |  |
| lv-t-k0-android | Latvian | lv | Latn | 299 | 0 | 0 (0) | 4 (0) | ltg_Latn, lvs_Latn |  |
| mk-t-k0-android-600dpi | Macedonian (600dpi) | mk | Cyrl | 178 | 0 | 0 (0) | 4 (0) | mkd_Cyrl |  |
| mk-t-k0-android-768dpi | Macedonian (768dpi) | mk | Cyrl | 177 | 0 | 0 (0) | 4 (0) | mkd_Cyrl |  |
| mk-t-k0-android | Macedonian | mk | Cyrl | 178 | 0 | 0 (0) | 4 (0) | mkd_Cyrl |  |
| mn-t-k0-android-600dpi | Mongolian (600dpi) | mn | Cyrl | 183 | 0 | 0 (0) | 4 (0) | khk_Cyrl |  |
| mn-t-k0-android-768dpi | Mongolian (768dpi) | mn | Cyrl | 182 | 0 | 0 (0) | 4 (0) | khk_Cyrl |  |
| mn-t-k0-android | Mongolian | mn | Cyrl | 183 | 0 | 0 (0) | 4 (0) | khk_Cyrl |  |
| ms-t-k0-android-600dpi | Malay (600dpi) | ms | Latn | 164 | 0 | 0 (0) | 4 (0) | bjn_Latn, ind_Latn, min_Latn, zsm_Latn |  |
| ms-t-k0-android-768dpi | Malay (768dpi) | ms | Latn | 163 | 0 | 0 (0) | 4 (0) | bjn_Latn, ind_Latn, min_Latn, zsm_Latn |  |
| ms-t-k0-android | Malay | ms | Latn | 164 | 0 | 0 (0) | 4 (0) | bjn_Latn, ind_Latn, min_Latn, zsm_Latn |  |
| nb-t-k0-android-600dpi | Norwegian Bokmål (600dpi) | nb | Latn | 164 | 0 | 0 (0) | 4 (0) | nob_Latn |  |
| nb-t-k0-android-768dpi | Norwegian Bokmål (768dpi) | nb | Latn | 163 | 0 | 0 (0) | 4 (0) | nob_Latn |  |
| nb-t-k0-android | Norwegian Bokmål | nb | Latn | 164 | 0 | 0 (0) | 4 (0) | nob_Latn |  |
| nl-BE-t-k0-android-600dpi | Dutch (Belgium) (600dpi) | nl | Latn | 238 | 0 | 0 (0) | 4 (0) | nld_Latn |  |
| nl-BE-t-k0-android-768dpi | Dutch (Belgium) (768dpi) | nl | Latn | 237 | 0 | 0 (0) | 4 (0) | nld_Latn |  |
| nl-BE-t-k0-android | Dutch (Belgium) | nl | Latn | 238 | 0 | 0 (0) | 4 (0) | nld_Latn |  |
| nl-t-k0-android-600dpi | Dutch (600dpi) | nl | Latn | 238 | 0 | 0 (0) | 4 (0) | nld_Latn |  |
| nl-t-k0-android-768dpi | Dutch (768dpi) | nl | Latn | 237 | 0 | 0 (0) | 4 (0) | nld_Latn |  |
| nl-t-k0-android | Dutch | nl | Latn | 238 | 0 | 0 (0) | 4 (0) | nld_Latn |  |
| pl-t-k0-android-600dpi | Polish (600dpi) | pl | Latn | 236 | 0 | 0 (0) | 4 (0) | pol_Latn |  |
| pl-t-k0-android-768dpi | Polish (768dpi) | pl | Latn | 235 | 0 | 0 (0) | 4 (0) | pol_Latn |  |
| pl-t-k0-android | Polish | pl | Latn | 236 | 0 | 0 (0) | 4 (0) | pol_Latn |  |
| pt-PT-t-k0-android-600dpi | Portuguese Portugal (600dpi) | pt | Latn | 238 | 0 | 0 (0) | 4 (0) | por_Latn |  |
| pt-PT-t-k0-android-768dpi | Portuguese Portugal (768dpi) | pt | Latn | 237 | 0 | 0 (0) | 4 (0) | por_Latn |  |
| pt-PT-t-k0-android | Portuguese Portugal | pt | Latn | 238 | 0 | 0 (0) | 4 (0) | por_Latn |  |
| pt-t-k0-android-600dpi | Portuguese Brazil (600dpi) | pt | Latn | 238 | 0 | 0 (0) | 4 (0) | por_Latn |  |
| pt-t-k0-android-768dpi | Portuguese Brazil (768dpi) | pt | Latn | 237 | 0 | 0 (0) | 4 (0) | por_Latn |  |
| pt-t-k0-android | Portuguese Brazil | pt | Latn | 238 | 0 | 0 (0) | 4 (0) | por_Latn |  |
| ro-t-k0-android-600dpi | Romanian (600dpi) | ro | Latn | 204 | 0 | 0 (0) | 4 (0) | ron_Latn |  |
| ro-t-k0-android-768dpi | Romanian (768dpi) | ro | Latn | 203 | 0 | 0 (0) | 4 (0) | ron_Latn |  |
| ro-t-k0-android | Romanian | ro | Latn | 204 | 0 | 0 (0) | 4 (0) | ron_Latn |  |
| ru-t-k0-android-600dpi | Russian (600dpi) | ru | Cyrl | 178 | 0 | 0 (0) | 4 (0) | rus_Cyrl |  |
| ru-t-k0-android-768dpi | Russian (768dpi) | ru | Cyrl | 177 | 0 | 0 (0) | 4 (0) | rus_Cyrl |  |
| ru-t-k0-android | Russian | ru | Cyrl | 178 | 0 | 0 (0) | 4 (0) | rus_Cyrl |  |
| sk-t-k0-android-600dpi | Slovak (600dpi) | sk | Latn | 301 | 0 | 0 (0) | 4 (0) | slk_Latn |  |
| sk-t-k0-android-768dpi | Slovak (768dpi) | sk | Latn | 300 | 0 | 0 (0) | 4 (0) | slk_Latn |  |
| sk-t-k0-android | Slovak | sk | Latn | 301 | 0 | 0 (0) | 4 (0) | slk_Latn |  |
| sl-t-k0-android-600dpi | Slovenian (600dpi) | sl | Latn | 174 | 0 | 0 (0) | 4 (0) | slv_Latn |  |
| sl-t-k0-android-768dpi | Slovenian (768dpi) | sl | Latn | 173 | 0 | 0 (0) | 4 (0) | slv_Latn |  |
| sl-t-k0-android | Slovenian | sl | Latn | 174 | 0 | 0 (0) | 4 (0) | slv_Latn |  |
| sr-t-k0-android-600dpi | Serbian (600dpi) | sr | Cyrl | 178 | 0 | 0 (0) | 4 (0) | srp_Cyrl |  |
| sr-t-k0-android-768dpi | Serbian (768dpi) | sr | Cyrl | 177 | 0 | 0 (0) | 4 (0) | srp_Cyrl |  |
| sr-t-k0-android | Serbian | sr | Cyrl | 178 | 0 | 0 (0) | 4 (0) | srp_Cyrl |  |
| sv-t-k0-android-600dpi | Swedish (600dpi) | sv | Latn | 266 | 0 | 0 (0) | 4 (0) | swe_Latn |  |
| sv-t-k0-android-768dpi | Swedish (768dpi) | sv | Latn | 265 | 0 | 0 (0) | 4 (0) | swe_Latn |  |
| sv-t-k0-android | Swedish | sv | Latn | 266 | 0 | 0 (0) | 4 (0) | swe_Latn |  |
| sw-t-k0-android-600dpi | Swahili (600dpi) | sw | Latn | 234 | 0 | 0 (0) | 4 (0) | swh_Latn |  |
| sw-t-k0-android-768dpi | Swahili (768dpi) | sw | Latn | 233 | 0 | 0 (0) | 4 (0) | swh_Latn |  |
| sw-t-k0-android | Swahili | sw | Latn | 234 | 0 | 0 (0) | 4 (0) | swh_Latn |  |
| th-t-k0-android-600dpi | Thai (600dpi) | th | Thai | 167 | 0 | 0 (0) | 3 (0) | tha_Thai |  |
| th-t-k0-android-768dpi | Thai (768dpi) | th | Thai | 166 | 0 | 0 (0) | 3 (0) | tha_Thai |  |
| th-t-k0-android | Thai | th | Thai | 167 | 0 | 0 (0) | 3 (0) | tha_Thai |  |
| tr-t-k0-android-600dpi | Turkish (600dpi) | tr | Latn | 222 | 0 | 0 (0) | 4 (0) | tur_Latn |  |
| tr-t-k0-android-768dpi | Turkish (768dpi) | tr | Latn | 221 | 0 | 0 (0) | 4 (0) | tur_Latn |  |
| tr-t-k0-android | Turkish | tr | Latn | 222 | 0 | 0 (0) | 4 (0) | tur_Latn |  |
| uk-t-k0-android-600dpi | Ukrainian (600dpi) | uk | Cyrl | 181 | 0 | 0 (0) | 4 (0) | ukr_Cyrl |  |
| uk-t-k0-android-768dpi | Ukrainian (768dpi) | uk | Cyrl | 180 | 0 | 0 (0) | 4 (0) | ukr_Cyrl |  |
| uk-t-k0-android | Ukrainian | uk | Cyrl | 181 | 0 | 0 (0) | 4 (0) | ukr_Cyrl |  |
| vi-t-k0-android-600dpi | Vietnamese (600dpi) | vi | Latn | 299 | 0 | 0 (0) | 4 (0) | vie_Latn |  |
| vi-t-k0-android-768dpi | Vietnamese (768dpi) | vi | Latn | 298 | 0 | 0 (0) | 4 (0) | vie_Latn |  |
| vi-t-k0-android | Vietnamese | vi | Latn | 299 | 0 | 0 (0) | 4 (0) | vie_Latn |  |
| zu-t-k0-android-600dpi | Zulu (600dpi) | zu | Latn | 232 | 0 | 0 (0) | 4 (0) | zul_Latn |  |
| zu-t-k0-android-768dpi | Zulu (768dpi) | zu | Latn | 231 | 0 | 0 (0) | 4 (0) | zul_Latn |  |
| zu-t-k0-android | Zulu | zu | Latn | 232 | 0 | 0 (0) | 4 (0) | zul_Latn |  |
