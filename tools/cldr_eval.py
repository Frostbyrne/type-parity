#!/usr/bin/env python3
"""Type Parity evaluator for the CLDR-43 keyboard platforms (windows, osx, android, chromeos).

Implements BENCH.md v1:
  * parse LDML keyboard XML into a set of producible strings with keystroke costs;
  * NFD-normalise each FLORES text and cover it with the NFD forms of producible strings by a
    minimum-cost DP; positions nothing can cover are skipped with a large penalty and counted;
  * report cov_letters / cov_all / kpc / untypeable for the best native and best "any" layout.

Usage:  python tools/cldr_eval.py [platform ...]     (default: all four)
        python tools/cldr_eval.py --check <platform> <layout-stem> <flores-code>
"""
import collections
import glob
import json
import os
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET

import langcodes
import regex
from langcodes.data_dicts import MACROLANGUAGES

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KB_DIR = os.path.join(ROOT, "data", "cldr43", "keyboards")
TEXT_DIR = os.path.join(ROOT, "data", "text")
RES_DIR = os.path.join(ROOT, "results")
PLATFORMS = ["windows", "osx", "android", "chromeos"]

PENALTY = 1000          # cost of skipping one untypeable counted character
LONGPRESS_COST = 2      # BENCH: a long-press alternative costs 2 (plus any layer modifiers)
INF = float("inf")

_ESC = re.compile(r"\\u\{([0-9A-Fa-f ]+)\}")


def unescape(s):
    """CLDR keyboard escapes: \\u{1E0D} (also tolerates several space-separated hex values)."""
    return _ESC.sub(lambda m: "".join(chr(int(h, 16)) for h in m.group(1).split()), s)


def key_output(s):
    """Key output text. Android Hindi writes dependent vowel signs as display strings with a
    dotted-circle base ("\u25CC\u093E"); the key types only the mark, so a leading U+25CC followed
    by a combining mark is dropped."""
    s = unescape(s)
    if len(s) > 1 and s[0] == "\u25cc" and unicodedata.category(s[1]).startswith("M"):
        s = s[1:]
    return s


# --------------------------------------------------------------------------- modifiers

SHIFT = {"shift", "shiftl", "shiftr"}
CAPS = {"caps"}
ALTGR = {"altr", "opt", "optl", "optr"}      # AltGr / Option
PLAIN_ALT = {"alt", "altl"}
CTRL = {"ctrl", "ctrll", "ctrlr"}
CMD = {"cmd"}


def alt_cost(alt):
    """Cost of one '+'-joined modifier combination, or None if it cannot produce text.

    '?' tokens are optional and dropped (cheapest choice). Shift and Caps (Caps-lock layers are
    Shift-equivalent per BENCH) cost 1 each; AltGr/Option costs 1; Windows Ctrl+Alt is the AltGr
    emulation and costs 1 as a unit. Combinations requiring Cmd, or Ctrl without any Alt, are
    command shortcuts / control codes and are treated as non-producing.
    """
    toks = [t.lower() for t in alt.split("+") if t and not t.endswith("?")]
    st = set(toks)
    if st & CMD:
        return None
    has_ctrl = bool(st & CTRL)
    has_altgr = bool(st & ALTGR)
    has_plain_alt = bool(st & PLAIN_ALT)
    if has_ctrl and not (has_altgr or has_plain_alt):
        return None
    if has_plain_alt and not has_ctrl and not has_altgr:
        return None      # bare left Alt = menu accelerator, not a text layer
    cost = (1 if st & SHIFT else 0) + (1 if st & CAPS else 0)
    if has_altgr:
        cost += 1
        if has_ctrl:
            cost += 1    # e.g. ChromeOS ctrl+altR, macOS ctrl+opt
    elif has_ctrl and has_plain_alt:
        cost += 1        # Ctrl+Alt == AltGr
    return cost


def modifiers_cost(mods):
    """Cheapest modifier cost over the space-separated alternatives; None = unusable keyMap."""
    if mods is None or not mods.strip():
        return 0
    costs = [c for c in (alt_cost(a) for a in mods.split()) if c is not None]
    return min(costs) if costs else None


# --------------------------------------------------------------------------- layout parsing

class Layout:
    pass


def locale_from_file(path):
    stem = os.path.basename(path)[:-4]
    return stem, stem.split("-t-k0")[0]


def parse_layout(path, platform):
    tree = ET.parse(path)
    root = tree.getroot()
    L = Layout()
    L.file = os.path.relpath(path, ROOT)
    L.stem, L.locale = locale_from_file(path)
    L.platform = platform
    names = [n.get("value") for n in root.iter("name")]
    L.name = names[0] if names else L.stem
    st = root.find("settings")
    L.settings = dict(st.attrib) if st is not None else {}
    L.issues = []
    if root.findall("import"):
        L.issues.append("import elements present (not resolved)")

    # key outputs: participating (can take part in transforms) vs transform="no"
    part = {}        # string -> min cost (keys that participate in transforms)
    noxf = {}        # string -> min cost (transform="no")
    longp = {}       # long-press outputs -> min cost
    L.n_keymaps = L.n_keymaps_skipped = 0
    L.base_outputs = []
    for km in root.findall("keyMap"):
        mc = modifiers_cost(km.get("modifiers"))
        L.n_keymaps += 1
        if not (km.get("modifiers") or "").strip():
            L.base_outputs = [unescape(m.get("to", "")) for m in km.findall("map")]
        if mc is None:
            L.n_keymaps_skipped += 1
            continue
        if km.findall("flicks"):
            L.issues.append("flicks not modelled")
        for m in km.findall("map"):
            to = key_output(m.get("to", ""))
            if to:
                tgt = noxf if m.get("transform") == "no" else part
                c = 1 + mc
                if c < tgt.get(to, INF):
                    tgt[to] = c
            lp = m.get("longPress")
            if lp:
                for tok in lp.split(" "):
                    tok = key_output(tok)
                    if tok:
                        c = LONGPRESS_COST + mc
                        if c < longp.get(tok, INF):
                            longp[tok] = c
            if m.get("multitap"):
                L.issues.append("multitap not modelled")

    # simple transforms (deadkeys / compose sequences)
    trans = []
    for ts in root.findall("transforms"):
        if ts.get("type") != "simple":
            L.issues.append("transforms type=%s ignored" % ts.get("type"))
            continue
        for t in ts.findall("transform"):
            if t.get("before") or t.get("after"):
                L.issues.append("transform context (before/after) ignored")
            trans.append((unescape(t.get("from", "")), unescape(t.get("to", ""))))
    froms = {f for f, _ in trans}
    prefixes = set()
    for f in froms:
        for k in range(1, len(f)):
            prefixes.add(f[:k])
    fail_omit = L.settings.get("transformFailure") == "omit"

    def is_dead(s):
        # A participating key output that starts a transform is a deadkey: its own output is
        # only seen through a transform when failures are omitted, or when the layout spells the
        # deadkey's literal through "<dk><space>" / "<dk><nbsp>" (Windows / macOS convention).
        if s not in prefixes:
            return False
        return fail_omit or (s + " ") in froms or (s + "\u00a0") in froms

    out = {}

    def add(s, c):
        if s and c < out.get(s, INF):
            out[s] = c

    L.n_dead = 0
    for s, c in part.items():
        if is_dead(s):
            L.n_dead += 1
        else:
            add(s, c)
    for s, c in noxf.items():
        add(s, c)
    for s, c in longp.items():
        add(s, c)

    # cost of a transform = cheapest decomposition of `from` into participating key outputs.
    # Second and later rounds also allow outputs of other transforms as components (chains).
    comp = dict(part)
    tcost = {}
    for _round in range(3):
        changed = False
        bylen = sorted(comp.items(), key=lambda kv: -len(kv[0]))
        for f, to in trans:
            n = len(f)
            best = [INF] * (n + 1)
            best[0] = 0
            for i in range(n):
                if best[i] == INF:
                    continue
                for s, c in bylen:
                    if f.startswith(s, i) and best[i] + c < best[i + len(s)]:
                        best[i + len(s)] = best[i] + c
            if best[n] < tcost.get((f, to), INF):
                tcost[(f, to)] = best[n]
                changed = True
        for (f, to), c in tcost.items():
            if to and c < comp.get(to, INF) and to not in prefixes:
                comp[to] = c
        if not changed:
            break
    L.n_trans = len(trans)
    L.n_trans_unresolved = len(trans) - len(tcost)
    for (f, to), c in tcost.items():
        add(to, c)
    L.raw_outputs = out

    # NFD forms, index by first code point
    nfd = {}
    for s, c in out.items():
        n = unicodedata.normalize("NFD", s)
        if c < nfd.get(n, INF):
            nfd[n] = c
    L.nfd = nfd
    L.single = {s: c for s, c in nfd.items() if len(s) == 1}
    L.multi = {s: c for s, c in nfd.items() if len(s) > 1}
    byfirst = collections.defaultdict(list)
    for s, c in nfd.items():
        byfirst[s[0]].append((s, c))
    L.byfirst = dict(byfirst)
    # grapheme-cluster view (cluster = one ccc=0 char + following ccc>0 marks)
    L.cbase = collections.defaultdict(list)   # base -> [(sorted mark tuple, cost)] single-cluster strings
    L.markonly = []                            # [(sorted mark tuple, cost)] strings made only of ccc>0 marks
    L.xstrings = set()                         # strings spanning more than one cluster
    for s, c in nfd.items():
        cc = [unicodedata.combining(ch) for ch in s]
        if all(cc):
            L.markonly.append((tuple(sorted(s)), c))
        elif cc[0] == 0 and all(cc[1:]):
            L.cbase[s[0]].append((tuple(sorted(s[1:])), c))
        elif any(x == 0 for x in cc[1:]):
            L.xstrings.add(s)
    L.cbase = dict(L.cbase)
    L.issues = sorted(set(L.issues))
    return L


# --------------------------------------------------------------------------- language matching

SCRIPT_EQ = {"Kore": "Hang", "Hang": "Hang", "Jpan": "Jpan", "Hira": "Jpan", "Kana": "Jpan"}


def norm_script(s):
    return SCRIPT_EQ.get(s, s)


SCRIPT_NAMES = [
    ("CANADIAN SYLLABICS", "Cans"), ("OL CHIKI", "Olck"), ("NEW TAI LUE", "Talu"), ("TAI LE", "Tale"),
    ("OLD ITALIC", "Ital"), ("PHAGS-PA", "Phag"), ("CJK", "Hani"),
    ("LATIN", "Latn"), ("CYRILLIC", "Cyrl"), ("ARABIC", "Arab"), ("DEVANAGARI", "Deva"), ("BENGALI", "Beng"),
    ("TIBETAN", "Tibt"), ("GREEK", "Grek"), ("ARMENIAN", "Armn"), ("HEBREW", "Hebr"), ("GEORGIAN", "Geor"),
    ("THAI", "Thai"), ("LAO", "Laoo"), ("KHMER", "Khmr"), ("MYANMAR", "Mymr"), ("ETHIOPIC", "Ethi"),
    ("TAMIL", "Taml"), ("TELUGU", "Telu"), ("KANNADA", "Knda"), ("MALAYALAM", "Mlym"), ("GUJARATI", "Gujr"),
    ("GURMUKHI", "Guru"), ("ORIYA", "Orya"), ("SINHALA", "Sinh"), ("HANGUL", "Hang"), ("HIRAGANA", "Jpan"),
    ("KATAKANA", "Jpan"), ("TIFINAGH", "Tfng"), ("CHEROKEE", "Cher"), ("THAANA", "Thaa"), ("SYRIAC", "Syrc"),
    ("MONGOLIAN", "Mong"), ("OGHAM", "Ogam"), ("RUNIC", "Runr"), ("GOTHIC", "Goth"), ("LISU", "Lisu"),
    ("SORA SOMPENG", "Sora"), ("OSMANYA", "Osma"), ("BUGINESE", "Bugi"), ("NKO", "Nkoo"), ("VAI", "Vaii"),
]


def char_script(ch):
    try:
        nm = unicodedata.name(ch)
    except ValueError:
        return None
    for pre, code in SCRIPT_NAMES:
        if nm.startswith(pre + " ") or nm == pre:
            return code
    # scripts not in the table (e.g. JAVANESE LETTER KA): still record that it is some non-Latin script
    m = re.match(r"(.+?) (?:CAPITAL |SMALL )?(?:LETTER|SYLLABLE|VOWEL|SIGN|CONSONANT|DIGIT)\b", nm)
    return "Other:" + m.group(1) if m else None


def observed_script(L):
    """Majority script of the letters on the unmodified layer (None if no letters there)."""
    cnt = collections.Counter()
    for s in L.base_outputs:
        for ch in s:
            if unicodedata.category(ch)[0] == "L":
                sc = char_script(ch)
                if sc:
                    cnt[sc] += 1
    return cnt.most_common(1)[0][0] if cnt else None


def assign_lang_script(L):
    tag = langcodes.standardize_tag(L.locale)
    lg = langcodes.Language.get(tag)
    L.lang = lg.language
    L.script_explicit = lg.script
    try:
        L.script_likely = lg.maximize().script
    except Exception:
        L.script_likely = None
    L.script_observed = observed_script(L)
    # explicit subtag > a non-Latin script actually typed by the base layer > likely-subtags guess.
    # (A Latin base layer under a non-Latin locale is an IME front end -- ja/ko/zh -- or a phonetic
    # layout -- chr, iu; those keep the locale's script.)
    if L.script_explicit:
        L.script = L.script_explicit
    elif L.script_observed and L.script_observed != "Latn":
        L.script = L.script_observed
    else:
        L.script = L.script_likely or L.script_observed


def flores_targets(code):
    l3, script = code.split("_")
    std = langcodes.Language.get(langcodes.standardize_tag(l3, macro=True)).language
    langs = {std}
    for k in (l3, std):
        if k in MACROLANGUAGES:
            langs.add(MACROLANGUAGES[k])
    return langs, script


# --------------------------------------------------------------------------- typing DP


IME_LANGS = {"zho_Hans", "zho_Hant", "yue_Hant", "jpn_Jpan", "kor_Hang", "amh_Ethi", "tir_Ethi"}
CORE_MIN = 5            # cov_letters_core ignores characters occurring fewer than 5 times in the text

# FLORES script suffix -> Unicode Script_Extensions values that count as "the language's own script"
FLORES_SCX = {"Hans": ["Hani"], "Hant": ["Hani"], "Jpan": ["Hani", "Hira", "Kana"], "Hang": ["Hang"]}


def own_script_re(script):
    scx = FLORES_SCX.get(script, [script])
    return regex.compile("|".join(r"\p{scx=%s}" % x for x in scx))


_RE_COMMON = regex.compile(r"\p{sc=Zyyy}")
_RE_INHERITED = regex.compile(r"\p{sc=Zinh}")


def is_counted(ch):
    return not ch.isspace() and ch not in "0123456789"


def is_letter(ch):
    return unicodedata.category(ch)[0] in "LM"


def canonical_nfd(raw):
    """NFD of raw, plus owner[i] = index (in raw, assumed NFC) of the character NFD position i came from.

    Per-character decomposition followed by the canonical-ordering algorithm (stable sort of each
    run of non-starters by combining class), carrying owners along; asserted equal to unicodedata's NFD.
    """
    cps, own = [], []
    for k, ch in enumerate(raw):
        for d in unicodedata.normalize("NFD", ch):
            cps.append(d)
            own.append(k)
    n = len(cps)
    i = 0
    while i < n:
        if unicodedata.combining(cps[i]):
            j = i
            while j < n and unicodedata.combining(cps[j]):
                j += 1
            if j - i > 1:
                run = sorted(zip(cps[i:j], own[i:j]), key=lambda x: unicodedata.combining(x[0]))
                cps[i:j] = [x[0] for x in run]
                own[i:j] = [x[1] for x in run]
            i = j
        else:
            i += 1
    t = "".join(cps)
    assert t == unicodedata.normalize("NFD", raw)
    return t, own


class Text:
    """A FLORES text. Counting unit = code point of the (NFC) input text; the DP runs on its NFD form
    and an input character is typeable iff every NFD code point it owns is covered."""

    def __init__(self, code):
        self.code = code
        with open(os.path.join(TEXT_DIR, code + ".txt"), encoding="utf-8") as f:
            raw = unicodedata.normalize("NFC", f.read())
        self.raw = raw
        self.t, self.own = canonical_nfd(raw)
        st = [0] * (len(raw) + 1)
        for i in range(len(self.own) - 1, -1, -1):
            st[self.own[i]] = i
        # NFC char k owns NFD positions [st[k], st[k+1]) except where reordering interleaves;
        # region boundaries below are always taken at positions where the owner changes cleanly.
        st[len(raw)] = len(self.own)
        self.st = st
        self.freq = collections.Counter(raw)
        self.decomp = {c: unicodedata.normalize("NFD", c) for c in self.freq}
        self.script = code.split("_")[1]
        own = own_script_re(self.script)
        # classify every distinct character of the text (whitespace and ASCII digits never count)
        self.cls = {}
        for c in self.freq:
            if not is_counted(c):
                self.cls[c] = "skip"
            elif own.match(c):
                self.cls[c] = "own"
            elif _RE_INHERITED.match(c):
                self.cls[c] = "inherited"
            elif _RE_COMMON.match(c):
                self.cls[c] = "common"
            else:
                self.cls[c] = "other"
        self.occ_cache = {}
        # cluster boundaries: a ccc=0 code point that starts a new input character
        t, own = self.t, self.own
        n = len(t)
        bnd = [i for i in range(n) if i == 0 or (unicodedata.combining(t[i]) == 0 and own[i] != own[i - 1])]
        bnd.append(n)
        self.bnd = bnd
        self.isb = set(bnd)
        self.cidx = {b: k for k, b in enumerate(bnd)}
        self.ckeys = []
        for a, b in zip(bnd, bnd[1:]):
            k0 = min(own[a:b])
            k1 = max(own[a:b]) + 1
            self.ckeys.append((t[a:b], raw[k0:k1], tuple(own[x] - k0 for x in range(a, b))))
        self.cluster_count = collections.Counter(self.ckeys)
        self.set_counting(None)

    def set_counting(self, base):
        """Counted set for cov_all: own-script + Script=Inherited characters, plus Script=Common ones
        only if the platform's base layout (`base`) can type them. cov_letters: own/inherited L*/M*."""
        def common_ok(c):
            return base is not None and char_single(c, self.decomp[c], base.single) is not None \
                or base is not None and self.decomp[c] in base.nfd
        cnt = {}
        for c, n in self.freq.items():
            k = self.cls[c]
            if k in ("own", "inherited") or (k == "common" and common_ok(c)):
                cnt[c] = n
        self.counted = cnt
        self.cset = frozenset(cnt)
        self.n_counted = sum(cnt.values())
        self.letters = {c for c in cnt if self.cls[c] in ("own", "inherited") and is_letter(c)}
        self.n_letters = sum(cnt[c] for c in self.letters)
        self.letters_core = {c for c in self.letters if cnt[c] >= CORE_MIN}
        self.n_letters_core = sum(cnt[c] for c in self.letters_core)
        self.ignored = collections.Counter({c: n for c, n in self.freq.items()
                                            if self.cls[c] != "skip" and c not in cnt})

    def occurrences(self, platform, by2):
        """Positions of every multi-code-point producible string of the platform in the NFD text."""
        if platform in self.occ_cache:
            return self.occ_cache[platform]
        t = self.t
        occ = collections.defaultdict(list)
        get = by2.get
        for i in range(len(t) - 1):
            lst = get(t[i:i + 2])
            if lst:
                for s in lst:
                    if t.startswith(s, i):
                        occ[s].append(i)
        self.occ_cache[platform] = occ
        return occ


def region_dp(r, rel, rawchars, byfirst, cset):
    """Exact min-cost cover of NFD string r whose position i belongs to input char rel[i].

    rawchars[k] = k-th input char of the region. Returns (keystrokes, set of untypeable rel indices).
    Keystrokes of strings lying wholly inside untypeable characters are not counted (kpc is over the
    typeable part)."""
    n = len(r)
    best = [INF] * (n + 1)
    back = [None] * (n + 1)
    best[0] = 0
    for i in range(n):
        b = best[i]
        ch = r[i]
        sk = b + (PENALTY if rawchars[rel[i]] in cset else 0)
        if sk < best[i + 1]:
            best[i + 1] = sk
            back[i + 1] = (i, None, 0)
        for s, c in byfirst.get(ch, ()):
            j = i + len(s)
            if j <= n and b + c < best[j] and r.startswith(s, i):
                best[j] = b + c
                back[j] = (i, s, c)
    used = []
    bad = set()
    j = n
    while j > 0:
        i, s, c = back[j]
        if s is None:
            if rawchars[rel[i]] in cset:
                bad.add(rel[i])
        else:
            used.append((i, j, c))
        j = i
    keys = sum(c for i, j, c in used if any(rel[x] not in bad for x in range(i, j)))
    return keys, bad


def char_single(ch, decomp, single):
    """Cost of typing input char ch with single-code-point strings only (None = untypeable)."""
    c = 0
    for d in decomp:
        x = single.get(d)
        if x is None:
            return None
        c += x
    return c


def cover_marks(R, L, pen):
    """Cheapest cover of the mark multiset R (sorted tuple) by mark-only strings, order ignored.
    pen(m) = penalty for leaving mark m untyped. Returns (cost incl. penalties, keys, skipped tuple)."""
    memo = {}

    def go(R):
        if not R:
            return (0, 0, ())
        if R in memo:
            return memo[R]
        m = R[0]
        c, k, sk = go(R[1:])
        best = (c + pen(m), k, (m,) + sk)
        rc = collections.Counter(R)
        for q, qc in L.markonly:
            if m in q:
                qq = collections.Counter(q)
                if all(rc[x] >= y for x, y in qq.items()):
                    rest = tuple(sorted((rc - qq).elements()))
                    c2, k2, sk2 = go(rest)
                    if c2 + qc < best[0]:
                        best = (c2 + qc, k2 + qc, sk2)
        memo[R] = best
        return best

    return go(R)


def cluster_cost(key, L, cset):
    """(keys, untypeable input chars) for one grapheme cluster.

    Candidates: (1) exact left-to-right cover of the cluster's NFD (region_dp); (2) when the cluster is
    base + >=2 combining marks, the order-free model: one producible string with that base whose marks are
    a sub-multiset of the cluster's marks, then mark-only strings for the rest (as multisets)."""
    nfd, raw, rel = key
    if len(nfd) == 1:
        if raw[0] not in cset:
            return (0, ())     # uncounted (whitespace, digits, other scripts...): skipped for free
        c = L.single.get(nfd)
        if c is not None:
            return (c, ())
        return (0, (raw[0],) if raw[0] in cset else ())
    k_ex, bad_ex = region_dp(nfd, rel, raw, L.byfirst, cset)
    best = (len(bad_ex), k_ex, bad_ex)
    if len(nfd) >= 3 and unicodedata.combining(nfd[0]) == 0 and all(unicodedata.combining(x) for x in nfd[1:]):
        b = nfd[0]
        marks = nfd[1:]
        mc = collections.Counter(marks)
        first_pos = {}
        for i, m in enumerate(marks, 1):
            first_pos.setdefault(m, []).append(i)

        def pen(m):
            return PENALTY if raw[rel[first_pos[m][0]]] in cset else 0

        opts = [(None, PENALTY if raw[rel[0]] in cset else 0, ())]
        for mt, c in L.cbase.get(b, ()):
            if all(mc[x] >= y for x, y in collections.Counter(mt).items()):
                opts.append((mt, c, mt))
        for mt, c, used in opts:
            rest = tuple(sorted((mc - collections.Counter(used)).elements()))
            cc, kk, skipped = cover_marks(rest, L, pen)
            bad = set()
            if mt is None and raw[rel[0]] in cset:
                bad.add(rel[0])
            taken = collections.Counter()
            for m in skipped:
                pos = first_pos[m][taken[m]]
                taken[m] += 1
                if raw[rel[pos]] in cset:
                    bad.add(rel[pos])
            keys = kk + (c if mt is not None else 0)
            if len(bad) == len(set(rel)):
                keys = 0
            cand = (len(bad), keys, bad)
            if cand[:2] < best[:2]:
                best = cand
    return (best[1], tuple(raw[x] for x in sorted(best[2])))


def evaluate(text, L, occ):
    """Cover the text with layout L, cluster by cluster (see cluster_cost), plus an exact DP over cluster
    boundaries inside regions where a producible string spanning several clusters matches the text."""
    cset = text.cset
    keys = 0
    untyp = collections.Counter()
    cc = {}
    for key, n in text.cluster_count.items():
        k, bad = cluster_cost(key, L, cset)
        cc[key] = (k, bad)
        keys += k * n
        for ch in bad:
            untyp[ch] += n
    spans = []
    isb, bnd, cidx = text.isb, text.bnd, text.cidx
    for s in occ.keys() & L.xstrings:
        ln = len(s)
        for p in occ[s]:
            q = p + ln
            if p in isb and q in isb and cidx[q] - cidx[p] >= 2:
                spans.append((p, q))
    if spans:
        spans.sort()
        regions = []
        a, b = spans[0]
        for p, q in spans[1:]:
            if p < b:
                b = max(b, q)
            else:
                regions.append((a, b))
                a, b = p, q
        regions.append((a, b))
        t, raw, own = text.t, text.raw, text.own
        memo = {}
        for a, b in regions:
            i0, i1 = cidx[a], cidx[b]
            ks = text.ckeys[i0:i1]
            mk = (t[a:b], tuple(ks))
            if mk not in memo:
                # DP over the cluster boundaries of the region
                nb = i1 - i0
                best = [(INF, 0)] * (nb + 1)
                back = [None] * (nb + 1)
                best[0] = (0, 0)
                for j in range(nb):
                    nbad, kk = best[j]
                    k, bad = cc[ks[j]]
                    cand = (nbad + len(bad), kk + k)
                    if cand < best[j + 1]:
                        best[j + 1] = cand
                        back[j + 1] = (j, ks[j])
                    pos = bnd[i0 + j]
                    for s2, c2 in L.byfirst.get(t[pos], ()):
                        q = pos + len(s2)
                        if q <= b and q in isb and cidx[q] - cidx[pos] >= 2 and t.startswith(s2, pos):
                            jj = cidx[q] - i0
                            cand = (nbad, kk + c2)
                            if cand < best[jj]:
                                best[jj] = cand
                                back[jj] = (j, None)
                bads = []
                j = nb
                while j > 0:
                    pj, key = back[j]
                    if key is not None:
                        bads.extend(cc[key][1])
                    j = pj
                memo[mk] = (best[nb][1], bads)
            k, bads = memo[mk]
            for key in ks:
                k0, bad0 = cc[key]
                keys -= k0
                for ch in bad0:
                    untyp[ch] -= 1
            keys += k
            for ch in bads:
                untyp[ch] += 1
    untyp = +untyp
    n_untyp = sum(untyp.values())
    n_untyp_let = sum(n for ch, n in untyp.items() if ch in text.letters)
    n_untyp_core = sum(n for ch, n in untyp.items() if ch in text.letters_core)
    typeable = text.n_counted - n_untyp
    return {
        "layout": L.stem,
        "cov_letters": round(1 - n_untyp_let / text.n_letters, 6) if text.n_letters else None,
        "cov_letters_core": round(1 - n_untyp_core / text.n_letters_core, 6) if text.n_letters_core else None,
        "cov_all": round(1 - n_untyp / text.n_counted, 6) if text.n_counted else None,
        "kpc": round(keys / typeable, 4) if typeable else None,
        "untypeable": [[ch, n] for ch, n in untyp.most_common(15)],
        "_n_untyp": n_untyp,
    }


def rank_key(res):
    return (-(res["cov_letters"] or 0.0), res["kpc"] if res["kpc"] is not None else INF)


# --------------------------------------------------------------------------- driver


def load_platform(platform):
    files = sorted(f for f in glob.glob(os.path.join(KB_DIR, platform, "*.xml"))
                   if not os.path.basename(f).startswith("_"))
    layouts = [parse_layout(f, platform) for f in files]
    for L in layouts:
        assign_lang_script(L)
    by2 = collections.defaultdict(set)
    for L in layouts:
        for s in L.multi:
            by2[s[:2]].add(s)
    by2 = {k: sorted(v, key=len) for k, v in by2.items()}
    return layouts, by2


NATIVE_MIN_COV = 0.5


def native_layouts(code, layouts, results=None):
    """Language must match (individual code or its macrolanguage) AND either the layout's script matches
    the FLORES script, or the layout types >= 50% of the text's own-script letters.

    Layout script = explicit locale subtag; else the non-Latin script its unmodified layer actually types
    (catches e.g. jv-t-k0-windows = Javanese script, uz-t-k0-windows = Cyrillic, N'Ko bm/dyu layouts);
    else the likely-subtags script of the locale."""
    langs, script = flores_targets(code)
    out = []
    for L in layouts:
        if L.lang not in langs:
            continue
        if norm_script(L.script) == norm_script(script):
            out.append(L)
        elif results is not None and (results[L.stem]["cov_letters"] or 0) >= NATIVE_MIN_COV:
            out.append(L)
    return out


def fmt_u(ch):
    return "U+%04X" % ord(ch)


def run_platform(platform, codes):
    layouts, by2 = load_platform(platform)
    outdir = os.path.join(RES_DIR, platform)
    os.makedirs(outdir, exist_ok=True)
    assign = collections.defaultdict(list)
    summary = {}
    base = next(L for L in layouts if L.stem == "en-t-k0-" + platform)
    for code in codes:
        text = Text(code)
        text.set_counting(base)
        occ = text.occurrences(platform, by2)
        results = {L.stem: evaluate(text, L, occ) for L in layouts}
        nat = native_layouts(code, layouts, results)
        for L in nat:
            assign[L.stem].append(code)
        out = {"code": code, "platform": platform, "ime_required": code in IME_LANGS,
               "native": None, "any": None,
               "counting": {"script": text.script, "base_layout": base.stem, "n_counted": text.n_counted,
                            "n_letters": text.n_letters, "n_letters_core": text.n_letters_core,
                            "ignored_top": [[c, n] for c, n in text.ignored.most_common(10)],
                            "n_ignored": sum(text.ignored.values())}}
        if nat:
            best = min((results[L.stem] for L in nat), key=rank_key)
            out["native"] = dict(best, n_native_layouts=len(nat))
        best_any = min(results.values(), key=rank_key)
        out["any"] = dict(best_any, n_native_layouts=len(nat))
        for k in ("native", "any"):
            if out[k]:
                out[k].pop("_n_untyp", None)
        with open(os.path.join(outdir, code + ".json"), "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False, indent=1)
        summary[code] = out
        print(platform, code, "native:", out["native"] and (out["native"]["layout"], out["native"]["cov_letters"], out["native"]["kpc"]),
              "any:", (best_any["layout"], best_any["cov_letters"], best_any["kpc"]), flush=True)
    write_layouts_md(platform, layouts, assign)
    return layouts, summary


def write_layouts_md(platform, layouts, assign):
    lines = ["# %s layouts (CLDR 43)" % platform, "",
             "Parsed %d layout files from `data/cldr43/keyboards/%s/`. `lang`/`script` come from the locale "
             "(script = explicit subtag, else langcodes likely-subtags). `FLORES matches` = texts for which the layout "
             "counts as native (language equal to the text's language or its ISO 639 macrolanguage, and same script)." % (len(layouts), platform), "",
             "Columns: producible = distinct producible strings (after NFD); dead = deadkey outputs only reachable via transforms; "
             "transforms = simple transforms parsed (unresolved = `from` not decomposable into key outputs); skipped keyMaps = "
             "Cmd/bare-Ctrl layers ignored.", "",
             "| file | name | lang | script | producible | dead | transforms (unresolved) | keyMaps (skipped) | FLORES matches | issues |",
             "|---|---|---|---|---|---|---|---|---|---|"]
    for L in layouts:
        lines.append("| %s | %s | %s | %s | %d | %d | %d (%d) | %d (%d) | %s | %s |" % (
            L.stem, L.name.replace("|", "/"), L.lang, L.script + ("" if L.script_explicit or L.script == L.script_likely else " (base layer; likely-subtags said %s)" % L.script_likely), len(L.nfd), L.n_dead, L.n_trans, L.n_trans_unresolved,
            L.n_keymaps, L.n_keymaps_skipped, ", ".join(assign.get(L.stem, [])) or "-", "; ".join(L.issues) or ""))
    with open(os.path.join(RES_DIR, platform, "LAYOUTS.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def check(platform, stem, code, quiet=False):
    path = os.path.join(KB_DIR, platform, stem + ".xml")
    L = parse_layout(path, platform)
    layouts, by2 = [L], collections.defaultdict(set)
    for s in L.multi:
        by2[s[:2]].add(s)
    text = Text(code)
    text.set_counting(parse_layout(os.path.join(KB_DIR, platform, "en-t-k0-%s.xml" % platform), platform))
    r = evaluate(text, L, text.occurrences("check:" + stem, by2))
    # cross-check of the region decomposition: one plain DP over every cluster boundary of the text
    t, bnd, cidx, isb = text.t, text.bnd, text.cidx, text.isb
    nb = len(bnd) - 1
    best = [(INF, 0)] * (nb + 1)
    back = [None] * (nb + 1)
    best[0] = (0, 0)
    for j in range(nb):
        nbad, kk = best[j]
        k, bad = cluster_cost(text.ckeys[j], L, text.cset)
        if (nbad + len(bad), kk + k) < best[j + 1]:
            best[j + 1] = (nbad + len(bad), kk + k)
            back[j + 1] = (j, bad)
        pos = bnd[j]
        for s2, c2 in L.byfirst.get(t[pos], ()):
            q = pos + len(s2)
            if q in isb and cidx[q] - j >= 2 and t.startswith(s2, pos) and (nbad, kk + c2) < best[cidx[q]]:
                best[cidx[q]] = (nbad, kk + c2)
                back[cidx[q]] = (j, ())
    ub = collections.Counter()
    j = nb
    while j > 0:
        pj, bad = back[j]
        ub.update(bad)
        j = pj
    nl = sum(n for ch, n in ub.items() if ch in text.letters)
    full = (round(1 - nl / text.n_letters, 6), round(1 - sum(ub.values()) / text.n_counted, 6),
            round(best[nb][1] / (text.n_counted - sum(ub.values())), 4))
    r["full_dp_check"] = "OK" if full == (r["cov_letters"], r["cov_all"], r["kpc"]) else "MISMATCH %s" % (full,)
    # reference: the strict v1 reading (concatenated NFD forms must equal the text's NFD, order-sensitive)
    keys, bad = region_dp(text.t, text.own, text.raw, L.byfirst, text.cset)
    ub = collections.Counter(text.raw[k] for k in bad)
    r["strict_order_cov_letters"] = round(1 - sum(n for ch, n in ub.items() if ch in text.letters) / text.n_letters, 6)
    r.pop("_n_untyp")
    r["untypeable"] = [[ch, fmt_u(ch), n] for ch, n in r["untypeable"]]
    if not quiet:
        print(json.dumps(r, ensure_ascii=False))
    return L, r


# --------------------------------------------------------------------------- reports

def lang_names():
    with open(os.path.join(ROOT, "data", "langs_summary.json"), encoding="utf-8") as f:
        return {d["code"]: d["name"] for d in json.load(f)}


def load_results(platform):
    out = {}
    for f in sorted(glob.glob(os.path.join(RES_DIR, platform, "*_*.json"))):
        with open(f, encoding="utf-8") as fh:
            d = json.load(fh)
        out[d["code"]] = d
    return out


def fmt_chars(unt, k=8):
    parts = []
    for ch, n in unt[:k]:
        shown = ("◌" + ch) if unicodedata.category(ch).startswith("M") else ch
        if ch in "|`*_\\":
            shown = "\\" + ch
        parts.append("%s (U+%04X)×%d" % (shown, ord(ch), n) if len(ch) == 1 else "%s×%d" % (ch, n))
    return ", ".join(parts)


def write_summary():
    names = lang_names()
    L = ["# Type Parity v1 -- CLDR-43 platforms summary", "",
         "Generated by `tools/cldr_eval.py --summary` from `results/<platform>/<code>.json` (204 FLORES-200 devtest texts). "
         "Coverage unit = code point of the NFC input text (whitespace and ASCII digits excluded); a character counts as "
         "typeable only if the DP covers all of its NFD code points. Caveats: see `results/<platform>/NOTES.md`.", ""]
    L += ["## Overview", "",
          "| platform | layouts | languages with native layout (of 197 non-IME) | native cov_letters >= 0.999 | >= 0.98 | < 0.9 | best `any` < 0.98 |",
          "|---|---|---|---|---|---|---|"]
    per = {}
    for p in PLATFORMS:
        R_all = load_results(p)
        R = {c: d for c, d in R_all.items() if not d.get("ime_required")}
        nat = [d for d in R.values() if d["native"]]
        c999 = sum(d["native"]["cov_letters"] >= 0.999 for d in nat)
        c98 = sum(d["native"]["cov_letters"] >= 0.98 for d in nat)
        c90 = sum(d["native"]["cov_letters"] < 0.9 for d in nat)
        bad_any = [d for d in R.values() if d["any"]["cov_letters"] < 0.98]
        nlay = len([f for f in glob.glob(os.path.join(KB_DIR, p, "*.xml")) if not os.path.basename(f).startswith("_")])
        per[p] = (R, nat, bad_any, R_all)
        L.append("| %s | %d | %d / %d | %d | %d | %d | %d |" % (p, nlay, len(nat), len(R), c999, c98, c90, len(bad_any)))
    L.append("")
    L.append("The cov_letters >= 0.999 / >= 0.98 / < 0.9 columns count only languages that have a native layout. "
             "`best any < 0.98` counts languages (of the 197 non-IME ones) for which no layout on the platform reaches 0.98. "
             "The 7 IME languages (%s) are excluded from every count above and reported separately at the end; "
             "CLDR keyboard data does not model IMEs, so their numbers mean little." % ", ".join(sorted(IME_LANGS)))
    L.append("")
    L.append("Counting (coordinator correction): only characters whose Script_Extensions include the text's FLORES script, "
             "plus Script=Inherited characters, count; Script=Common characters count toward cov_all only if the platform's "
             "base layout (`en-t-k0-<platform>`) can type them. `cov_letters_core` ignores letters occurring < 5 times in the text.")
    for p in PLATFORMS:
        R, nat, bad_any, R_all = per[p]
        L += ["", "## %s" % p, ""]
        L += ["### Languages with a native layout (%d)" % len(nat), "",
              "| code | language | native layout | cov_letters | core | cov_all | kpc | #native | top untypeable (native) |",
              "|---|---|---|---|---|---|---|---|---|"]
        for d in sorted(nat, key=lambda d: (d["native"]["cov_letters"], d["code"])):
            n = d["native"]
            L.append("| %s | %s | %s | %.4f | %.4f | %.4f | %s | %d | %s |" % (
                d["code"], names.get(d["code"], ""), n["layout"], n["cov_letters"], n["cov_letters_core"] or 0, n["cov_all"],
                n["kpc"], n["n_native_layouts"], fmt_chars(n["untypeable"], 5)))
        L += ["", "### Worst languages by best `any` layout (cov_letters < 0.98: %d languages; 25 worst shown)" % len(bad_any), "",
              "| code | language | native cov_letters | best any layout | any cov_letters | top untypeable (any) |",
              "|---|---|---|---|---|---|"]
        for d in sorted(bad_any, key=lambda d: (d["any"]["cov_letters"], d["code"]))[:25]:
            a = d["any"]
            L.append("| %s | %s | %s | %s | %.4f | %s |" % (
                d["code"], names.get(d["code"], ""), "%.4f" % d["native"]["cov_letters"] if d["native"] else "no layout",
                a["layout"], a["cov_letters"], fmt_chars(a["untypeable"], 6)))
        rest = sorted(bad_any, key=lambda d: (d["any"]["cov_letters"], d["code"]))[25:]
        if rest:
            L += ["", "Also below 0.98 with best `any`: " + ", ".join(
                "%s (%.3f)" % (d["code"], d["any"]["cov_letters"]) for d in rest)]
    L += ["", "## IME languages (excluded from the counts above)", "",
          "| code | language | " + " | ".join("%s native / any cov_letters" % p for p in PLATFORMS) + " |",
          "|---|---|" + "---|" * len(PLATFORMS)]
    for c in sorted(IME_LANGS):
        cells = []
        for p in PLATFORMS:
            d = per[p][3].get(c)
            if not d:
                cells.append("-")
                continue
            nv = "%.3f (%s)" % (d["native"]["cov_letters"], d["native"]["layout"]) if d["native"] else "none"
            cells.append("%s / %.3f" % (nv, d["any"]["cov_letters"]))
        L.append("| %s | %s | %s |" % (c, names.get(c, ""), " | ".join(cells)))
    with open(os.path.join(RES_DIR, "SUMMARY_cldr.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")


SANITY = {
    "windows": [("en-t-k0-windows", "eng_Latn"), ("fr-t-k0-windows", "fra_Latn"), ("vi-t-k0-windows", "vie_Latn"),
                ("yo-t-k0-windows", "yor_Latn"), ("hi-t-k0-windows", "hin_Deva"), ("hi-t-k0-windows-legacy", "hin_Deva")],
    "osx": [("en-t-k0-osx", "eng_Latn"), ("fr-t-k0-osx", "fra_Latn"), ("vi-t-k0-osx", "vie_Latn"), ("hi-t-k0-osx", "hin_Deva")],
    "android": [("en-t-k0-android", "eng_Latn"), ("fr-t-k0-android", "fra_Latn"), ("vi-t-k0-android", "vie_Latn"),
                ("hi-t-k0-android", "hin_Deva")],
    "chromeos": [("en-t-k0-chromeos", "eng_Latn"), ("fr-t-k0-chromeos", "fra_Latn")],
}

COMMON_NOTES = """## Model summary (what the parser does)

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
- **Escapes**: `\\u{XXXX}` (also several space-separated hex values) in `to`, `from`, `longPress`. A literal backslash
  is literal (e.g. Yoruba's `\\` deadkey).
- **longPress** (Android only in this data): each space-separated item costs 2 + the keyMap's modifier cost.
- **transforms type="simple"** (deadkeys/compose): the cost of `to` is the cheapest decomposition of `from` into
  key outputs that participate in transforms (keys with `transform="no"` are excluded), with up to two further rounds
  allowing outputs of other transforms as components. A key output that is a proper prefix of some `from` is a
  *deadkey* and is NOT itself producible when the layout says failures are omitted (`transformFailure="omit"`,
  ChromeOS) or when the layout spells its literal as `<dk><space>` / `<dk><NBSP>` (Windows/macOS convention; the
  literal then costs dk+space through that transform). Otherwise (e.g. macOS Hindi nukta that only starts a
  `<nukta><virama>` transform) the key output stays producible on its own.
- **Display artefact**: a leading U+25CC DOTTED CIRCLE followed by a combining mark (Android Hindi vowel-sign keys
  `\\u25CC\\u093E`) is dropped; the key types the mark only.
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
"""

PLATFORM_NOTES = {
    "windows": """## Windows-specific caveats

- `srb-t-k0-windows` (Sora) contains Georgian code points (U+10Dx) where Sora Sompeng (U+110Dx) is expected: a
  CLDR data error; its observed script is reported as Geor. Not relevant to any FLORES text.
- `hy-AREVMDA` standardises to `hyw` (Western Armenian), so it is not native for hye_Armn.
- `ja`, `ko`, `zh*` layouts are the IME front ends and type only Latin; their languages are IME languages.
- `uz-t-k0-windows` is "Uzbek Cyrillic" (no native layout for uzn_Latn); the N'Ko layouts (bm, dyu, man) and
  Buginese/Javanese-script layouts are not native for the Latin-script FLORES texts.
- US English has no deadkeys, so accented letters in foreign names in eng_Latn are genuinely untypeable.
""",
    "osx": """## macOS-specific caveats

- macOS deadkey states appear in CLDR as placeholder characters (e.g. `Ř` on lt-osx) followed by transforms; the
  deadkey rule above (literal only via `<dk><space>`) keeps such placeholders from counting as typeable letters.
- `ckb-t-k0-osx` lacks U+06D5 ە and U+06A9 ک in this snapshot (Central Kurdish native cov is low); `fa` works better.
- `ms-t-k0-osx` is "Jawi-QWERTY" (Arabic script): native for Arabic-script Malay-macrolanguage texts (bjn_Arab, min_Arab).
- Option layers are AltGr-equivalent (cost 1); Cmd layers are dropped.
""",
    "android": """## Android-specific caveats

- The CLDR 43 Android snapshots are often incomplete phone layouts: `hi-t-k0-android*` has no shift layer
  (independent vowels and aspirated consonants such as ए श थ अ are missing), `nb-t-k0-android*` lacks å/ø/æ,
  `fa-t-k0-android*` types Arabic yeh U+064A instead of Farsi yeh U+06CC, `ka-t-k0-android*` lacks several letters.
  Low Android scores often reflect these data gaps rather than the real Gboard/AOSP keyboards.
- The `opt` keyMap is the symbols layer; switching to it is modelled like a modifier (+1). Long-press = 2.
- `-600dpi` / `-768dpi` tablet variants are separate layouts (near duplicates).
- Android files have no transforms; accents come from long-press lists.
""",
    "chromeos": """## ChromeOS-specific caveats

- ChromeOS deadkeys output combining marks (e.g. U+0301) and use `transformFailure="omit"`, so the bare mark is only
  producible through transforms such as `U+0301 NBSP -> U+0301`.
- `be-t-k0-chromeos` in this snapshot has no і (U+0456) / ў (U+045E) (Russian-like letters instead): data gap.
- Only 54 layouts, almost all European; no Arabic, Indic or Southeast Asian layouts exist in this platform's data.
""",
}


def write_notes(platform):
    names = lang_names()
    R = load_results(platform)
    L = ["# %s -- parser notes and sanity checks (CLDR 43)" % platform, "", COMMON_NOTES, PLATFORM_NOTES[platform]]
    L += ["## Sanity checks", "", "Direct evaluation of named layouts (`tools/cldr_eval.py --check <platform> <layout> <code>`). "
          "`strict` = cov_letters under the strict order-sensitive reading (concatenated NFD must equal text NFD); "
          "`full-DP` = the region decomposition agrees with one plain DP over the whole text.", "",
          "| layout | text | cov_letters | core | cov_all | kpc | strict | full-DP | top untypeable |", "|---|---|---|---|---|---|---|---|---|"]
    for stem, code in SANITY[platform]:
        Lr, r = check(platform, stem, code, quiet=True)
        L.append("| %s | %s | %.6f | %.6f | %.6f | %s | %.6f | %s | %s |" % (
            stem, code, r["cov_letters"], r["cov_letters_core"], r["cov_all"], r["kpc"], r["strict_order_cov_letters"],
            r["full_dp_check"], fmt_chars([[c, n] for c, _, n in r["untypeable"]], 6)))
        if stem.startswith("fr-"):
            costs = ", ".join("%s=%s" % (ch, Lr.nfd.get(unicodedata.normalize("NFD", ch), "untypeable"))
                              for ch in "éèêâëîôûçàÉÊœ")
            L.append("")
            L.append("  French keystroke costs on %s: %s" % (stem, costs))
            L.append("")
    L += ["", "### Vietnamese, Yoruba, Javanese (from the result JSONs)", "",
          "| code | native layout | native cov_letters | native kpc | best any | any cov_letters | any kpc |", "|---|---|---|---|---|---|---|"]
    for code in ("vie_Latn", "yor_Latn", "jav_Latn"):
        d = R[code]
        n, a = d["native"], d["any"]
        L.append("| %s | %s | %s | %s | %s | %.6f | %s |" % (
            code, n["layout"] if n else "null", "%.6f" % n["cov_letters"] if n else "-", n["kpc"] if n else "-",
            a["layout"], a["cov_letters"], a["kpc"]))
    nulls = sorted(c for c, d in R.items() if d["native"] is None)
    L += ["", "### Languages with no native layout (`native: null`): %d of %d" % (len(nulls), len(R)), "",
          ", ".join(nulls), ""]
    for code in ("uzn_Latn", "swh_Latn", "yor_Latn", "lao_Laoo"):
        if code in R and R[code]["native"] is None:
            L.append("Example: %s (%s) has `native: null`; best any = %s (cov_letters %.4f)." % (
                code, names.get(code, ""), R[code]["any"]["layout"], R[code]["any"]["cov_letters"]))
            break
    with open(os.path.join(RES_DIR, platform, "NOTES.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")


def main():
    args = sys.argv[1:]
    if args and args[0] == "--summary":
        write_summary()
        return
    if args and args[0] == "--notes":
        for p in args[1:] or PLATFORMS:
            write_notes(p)
        return
    if args and args[0] == "--check":
        check(*args[1:4])
        return
    plats = args or PLATFORMS
    codes = sorted(f[:-4] for f in os.listdir(TEXT_DIR) if f.endswith(".txt"))
    for p in plats:
        run_platform(p, codes)


if __name__ == "__main__":
    main()
