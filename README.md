# Type Parity: can you type your language?

For each of **204 languages** (the same FLORES-200 text in each), we measure how much of the language's own-script text can be typed with the keyboard layouts **built into** each platform, and at what cost in keystrokes. We then generate completed layouts for the languages that are left out.

Status: work in progress. The Linux XKB evaluation and the generated layouts are being finalized.

## Platforms and data
* **Linux:** xkeyboard-config as installed (current).
* **Windows, macOS, Android, ChromeOS:** platform layout data from Unicode CLDR release 43, the last release that shipped platform keyboard data. These are snapshots from about 2013 to 2018. Android and ChromeOS have since added many layouts (for example through Gboard), so treat those two platforms as historical.

Method and counting rules: [BENCH.md](BENCH.md). Per-platform caveats: `results/<platform>/NOTES.md`. Summary so far: [results/SUMMARY_cldr.md](results/SUMMARY_cldr.md).

Data: FLORES-200 (CC BY-SA 4.0). CLDR keyboard data (Unicode License). Code: MIT.
