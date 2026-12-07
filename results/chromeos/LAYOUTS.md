# chromeos layouts (CLDR 43)

Parsed 54 layout files from `data/cldr43/keyboards/chromeos/`. `lang`/`script` come from the locale (script = explicit subtag, else langcodes likely-subtags). `FLORES matches` = texts for which the layout counts as native (language equal to the text's language or its ISO 639 macrolanguage, and same script).

Columns: producible = distinct producible strings (after NFD); dead = deadkey outputs only reachable via transforms; transforms = simple transforms parsed (unresolved = `from` not decomposable into key outputs); skipped keyMaps = Cmd/bare-Ctrl layers ignored.

| file | name | lang | script | producible | dead | transforms (unresolved) | keyMaps (skipped) | FLORES matches | issues |
|---|---|---|---|---|---|---|---|---|---|
| be-t-k0-chromeos | Belarusian | be | Cyrl | 100 | 0 | 0 (0) | 8 (0) | bel_Cyrl |  |
| bg-t-k0-chromeos-qwerty | Bulgaria - Traditional phonetic | bg | Cyrl | 124 | 0 | 0 (0) | 8 (0) | bul_Cyrl |  |
| bg-t-k0-chromeos | Bulgaria | bg | Cyrl | 121 | 0 | 0 (0) | 8 (0) | bul_Cyrl |  |
| ca-t-k0-chromeos | Spain - Catalan variant with middle-dot L | ca | Latn | 496 | 11 | 531 (106) | 8 (0) | cat_Latn |  |
| cs-t-k0-chromeos-qwerty | Czech (qwerty) | cs | Latn | 524 | 13 | 566 (73) | 8 (0) | ces_Latn |  |
| cs-t-k0-chromeos | Czechia | cs | Latn | 489 | 13 | 566 (81) | 8 (0) | ces_Latn |  |
| da-t-k0-chromeos | Denmark | da | Latn | 517 | 12 | 531 (104) | 8 (0) | dan_Latn |  |
| de-BE-t-k0-chromeos | Belgium | de | Latn | 529 | 13 | 537 (72) | 8 (0) | deu_Latn |  |
| de-CH-t-k0-chromeos | Switzerland | de | Latn | 562 | 13 | 543 (32) | 8 (0) | deu_Latn |  |
| de-t-k0-chromeos-extended | Germany - Neo 2 | de | Latn | 653 | 13 | 619 (70) | 7 (2) | deu_Latn |  |
| de-t-k0-chromeos | Germany | de | Latn | 599 | 14 | 544 (0) | 8 (0) | deu_Latn |  |
| el-t-k0-chromeos | Greece | el | Grek | 367 | 9 | 232 (0) | 8 (0) | ell_Grek |  |
| en-CA-t-k0-chromeos | Canada - English | en | Latn | 95 | 0 | 0 (0) | 4 (0) | eng_Latn |  |
| en-GB-t-k0-chromeos-dvorak | United Kingdom - Dvorak | en | Latn | 402 | 10 | 596 (223) | 8 (0) | eng_Latn |  |
| en-GB-t-k0-chromeos | United Kingdom - Extended - Winkeys | en | Latn | 493 | 12 | 553 (101) | 8 (0) | eng_Latn |  |
| en-t-k0-chromeos-colemak | USA - Colemak | en | Latn | 524 | 13 | 535 (0) | 8 (0) | eng_Latn |  |
| en-t-k0-chromeos-dvorak | USA - Dvorak | en | Latn | 398 | 10 | 349 (0) | 7 (0) | eng_Latn |  |
| en-t-k0-chromeos-extended-var | USA - International (AltGr dead keys) | en | Latn | 640 | 16 | 676 (0) | 8 (0) | eng_Latn |  |
| en-t-k0-chromeos-extended | USA - International (with dead keys) | en | Latn | 640 | 16 | 674 (0) | 8 (0) | eng_Latn |  |
| en-t-k0-chromeos | USA | en | Latn | 95 | 0 | 0 (0) | 4 (0) | eng_Latn |  |
| es-419-t-k0-chromeos | Spanish (Latin American) | es | Latn | 479 | 11 | 529 (140) | 8 (0) | spa_Latn |  |
| es-t-k0-chromeos | Spain | es | Latn | 496 | 11 | 531 (106) | 8 (0) | spa_Latn |  |
| et-t-k0-chromeos | Estonia | et | Latn | 478 | 11 | 553 (139) | 8 (0) | est_Latn |  |
| fi-t-k0-chromeos | Finland | fi | Latn | 702 | 18 | 725 (0) | 8 (0) | fin_Latn |  |
| fr-BE-t-k0-chromeos | Belgium | fr | Latn | 529 | 13 | 537 (72) | 8 (0) | fra_Latn |  |
| fr-CA-t-k0-chromeos-intl | Canadian Multilingual | fr | Latn | 247 | 4 | 501 (328) | 8 (3) | fra_Latn |  |
| fr-CA-t-k0-chromeos | Canada | fr | Latn | 275 | 5 | 195 (0) | 7 (0) | fra_Latn |  |
| fr-CH-t-k0-chromeos | Switzerland - French | fr | Latn | 562 | 13 | 543 (32) | 8 (0) | fra_Latn |  |
| fr-t-k0-chromeos | France | fr | Latn | 525 | 12 | 537 (84) | 8 (0) | fra_Latn |  |
| he-t-k0-chromeos | Israel | he | Hebr | 112 | 0 | 0 (0) | 5 (0) | heb_Hebr |  |
| hr-t-k0-chromeos | Croatia | hr | Latn | 573 | 14 | 533 (0) | 8 (0) | hrv_Latn |  |
| hu-t-k0-chromeos | Hungary | hu | Latn | 506 | 13 | 566 (74) | 8 (0) | hun_Latn |  |
| hy-t-k0-chromeos | Armenian | hy | Armn | 97 | 0 | 0 (0) | 4 (0) | hye_Armn |  |
| is-t-k0-chromeos | Icelandic | is | Latn | 603 | 14 | 561 (0) | 8 (0) | isl_Latn |  |
| it-t-k0-chromeos | Italy | it | Latn | 429 | 11 | 539 (185) | 8 (0) | ita_Latn |  |
| ja-t-k0-chromeos | Japanese | ja | Jpan | 95 | 0 | 0 (0) | 4 (0) | jpn_Jpan |  |
| ka-t-k0-chromeos | Georgian | ka | Geor | 118 | 0 | 0 (0) | 5 (0) | kat_Geor |  |
| lt-t-k0-chromeos | Lithuanian | lt | Latn | 546 | 12 | 534 (47) | 8 (0) | lit_Latn |  |
| lv-t-k0-chromeos | Latvia - Apostrophe (') variant | lv | Latn | 152 | 0 | 0 (0) | 8 (0) | ltg_Latn, lvs_Latn |  |
| mn-t-k0-chromeos | Mongolian | mn | Cyrl | 134 | 0 | 0 (0) | 6 (0) | khk_Cyrl |  |
| nb-t-k0-chromeos | Norway | nb | Latn | 439 | 10 | 559 (222) | 8 (0) | nob_Latn |  |
| nl-BE-t-k0-chromeos | Belgium | nl | Latn | 529 | 13 | 537 (72) | 8 (0) | nld_Latn |  |
| pl-t-k0-chromeos | Poland | pl | Latn | 570 | 14 | 539 (7) | 8 (0) | pol_Latn |  |
| pt-PT-t-k0-chromeos | Portugal | pt | Latn | 586 | 14 | 531 (0) | 8 (0) | por_Latn |  |
| pt-t-k0-chromeos | Brazil | pt | Latn | 497 | 11 | 532 (104) | 8 (0) | por_Latn |  |
| ro-t-k0-chromeos | Romania | ro | Latn | 445 | 12 | 401 (0) | 8 (0) | ron_Latn |  |
| ru-t-k0-chromeos-qwerty | Russia - Phonetic | ru | Cyrl | 97 | 0 | 0 (0) | 4 (0) | rus_Cyrl |  |
| ru-t-k0-chromeos | Russia | ru | Cyrl | 97 | 0 | 0 (0) | 7 (0) | rus_Cyrl |  |
| sk-t-k0-chromeos | Slovakia | sk | Latn | 489 | 13 | 571 (82) | 8 (0) | slk_Latn |  |
| sl-t-k0-chromeos | Slovenia | sl | Latn | 519 | 13 | 533 (70) | 8 (0) | slv_Latn |  |
| sr-t-k0-chromeos | Serbia | sr | Cyrl | 222 | 6 | 95 (0) | 6 (0) | srp_Cyrl |  |
| sv-t-k0-chromeos | Sweden | sv | Latn | 523 | 11 | 566 (119) | 8 (0) | swe_Latn |  |
| tr-t-k0-chromeos | Turkey | tr | Latn | 376 | 7 | 562 (278) | 8 (0) | tur_Latn |  |
| uk-t-k0-chromeos | Ukraine | uk | Cyrl | 136 | 0 | 0 (0) | 8 (0) | ukr_Cyrl |  |
