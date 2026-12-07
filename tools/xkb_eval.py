#!/usr/bin/env python3
"""Type Parity evaluator for platform `linux-xkb`.

Layouts: every layout and variant in /usr/share/X11/xkb/rules/evdev.xml,
compiled with libxkbcommon (ctypes). Dead keys are resolved through
/usr/share/X11/locale/en_US.UTF-8/Compose; <Multi_key> sequences are excluded.

Run:  nice -n 19 taskset -c 7 .venv-xkb/bin/python tools/xkb_eval.py
      (add --summary to only rebuild results/SUMMARY_xkb.md)

Importable API:
  load_layout(layout, variant='') -> {nfd_string: (cost, key_description)}
  evaluate(code, producible)      -> result dict for FLORES text `code`
                                     (producible values may be cost or (cost, desc))
"""
import ctypes
import ctypes.util
import json
import re
import sys
import time
import unicodedata
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

import langcodes
import regex
from langcodes.data_dicts import MACROLANGUAGES

ROOT = Path(__file__).resolve().parent.parent
XKB = Path('/usr/share/X11/xkb')
RULES_XML = XKB / 'rules' / 'evdev.xml'
COMPOSE = Path('/usr/share/X11/locale/en_US.UTF-8/Compose')
OUT = ROOT / 'results' / 'linux-xkb'
PLATFORM = 'linux-xkb'
PENALTY = 10 ** 6  # cost of skipping an untypeable code point
CORE_MIN = 5       # cov_letters_core ignores characters seen fewer times than this
IME_REQUIRED = {'zho_Hans', 'zho_Hant', 'yue_Hant', 'jpn_Jpan', 'kor_Hang', 'amh_Ethi', 'tir_Ethi'}
# FLORES script suffix -> ISO 15924 codes accepted in Script_Extensions
SCRIPT_MAP = {'Hans': ['Hani'], 'Hant': ['Hani'], 'Jpan': ['Hani', 'Hira', 'Kana'],
              'Hang': ['Hang']}

# ---------------------------------------------------------------- ctypes ---
lib = ctypes.CDLL(ctypes.util.find_library('xkbcommon') or 'libxkbcommon.so.0')


class RuleNames(ctypes.Structure):
    _fields_ = [(n, ctypes.c_char_p) for n in
                ('rules', 'model', 'layout', 'variant', 'options')]


vp, u32, c_int, c_size = ctypes.c_void_p, ctypes.c_uint32, ctypes.c_int, ctypes.c_size_t
lib.xkb_context_new.restype = vp
lib.xkb_context_new.argtypes = [c_int]
lib.xkb_keymap_new_from_names.restype = vp
lib.xkb_keymap_new_from_names.argtypes = [vp, ctypes.POINTER(RuleNames), c_int]
lib.xkb_keymap_unref.argtypes = [vp]
lib.xkb_keymap_min_keycode.restype = u32
lib.xkb_keymap_min_keycode.argtypes = [vp]
lib.xkb_keymap_max_keycode.restype = u32
lib.xkb_keymap_max_keycode.argtypes = [vp]
lib.xkb_keymap_num_layouts_for_key.restype = u32
lib.xkb_keymap_num_layouts_for_key.argtypes = [vp, u32]
lib.xkb_keymap_num_levels_for_key.restype = u32
lib.xkb_keymap_num_levels_for_key.argtypes = [vp, u32, u32]
lib.xkb_keymap_key_get_syms_by_level.restype = c_int
lib.xkb_keymap_key_get_syms_by_level.argtypes = [vp, u32, u32, u32, ctypes.POINTER(ctypes.POINTER(u32))]
lib.xkb_keymap_key_get_mods_for_level.restype = c_size
lib.xkb_keymap_key_get_mods_for_level.argtypes = [vp, u32, u32, u32, ctypes.POINTER(u32), c_size]
lib.xkb_keymap_num_mods.restype = u32
lib.xkb_keymap_num_mods.argtypes = [vp]
lib.xkb_keymap_mod_get_name.restype = ctypes.c_char_p
lib.xkb_keymap_mod_get_name.argtypes = [vp, u32]
lib.xkb_keymap_key_get_name.restype = ctypes.c_char_p
lib.xkb_keymap_key_get_name.argtypes = [vp, u32]
lib.xkb_state_new.restype = vp
lib.xkb_state_new.argtypes = [vp]
lib.xkb_state_unref.argtypes = [vp]
lib.xkb_state_update_key.restype = c_int
lib.xkb_state_update_key.argtypes = [vp, u32, c_int]
lib.xkb_state_serialize_mods.restype = u32
lib.xkb_state_serialize_mods.argtypes = [vp, c_int]
lib.xkb_keysym_to_utf8.restype = c_int
lib.xkb_keysym_to_utf8.argtypes = [u32, ctypes.c_char_p, c_size]
lib.xkb_keysym_get_name.restype = c_int
lib.xkb_keysym_get_name.argtypes = [u32, ctypes.c_char_p, c_size]
lib.xkb_keysym_from_name.restype = u32
lib.xkb_keysym_from_name.argtypes = [ctypes.c_char_p, c_int]

CTX = lib.xkb_context_new(0)
XKB_STATE_MODS_EFFECTIVE = 1 << 3

# Physical keys of a standard pc105 keyboard. Virtual keycodes such as <LVL3>,
# <MDSW>, <ALT>, <META>, <SUPR>, <HYPR> and the <Ixxx>/<FKxx> media/function keys
# are not used: <LVL3> always carries ISO_Level3_Shift, even on layouts where
# no physical key reaches level 3.
_MAIN = ({f'AE{i:02d}' for i in range(1, 13)} | {f'AD{i:02d}' for i in range(1, 13)}
         | {f'AC{i:02d}' for i in range(1, 12)} | {f'AB{i:02d}' for i in range(1, 11)}
         | {'TLDE', 'BKSL', 'LSGT', 'SPCE', 'AC12'})
_KEYPAD = {'KP0', 'KP1', 'KP2', 'KP3', 'KP4', 'KP5', 'KP6', 'KP7', 'KP8', 'KP9',
           'KPDL', 'KPDV', 'KPMU', 'KPSU', 'KPAD', 'KPEN'}
CHAR_KEYS = _MAIN | _KEYPAD
MOD_KEYS = _MAIN | {'LFSH', 'RTSH', 'CAPS', 'LCTL', 'RCTL', 'LALT', 'RALT',
                    'LWIN', 'RWIN', 'COMP', 'MENU'}


def keysym_name(ks):
    buf = ctypes.create_string_buffer(64)
    lib.xkb_keysym_get_name(ks, buf, 64)
    return buf.value.decode()


def keysym_utf8(ks):
    buf = ctypes.create_string_buffer(16)
    n = lib.xkb_keysym_to_utf8(ks, buf, 16)
    if n <= 0:
        return ''
    s = buf.value.decode('utf-8', 'replace')
    if any(unicodedata.category(c) == 'Cc' for c in s):
        return ''  # BackSpace, Tab, Return, Escape, Delete ...
    return s


# --------------------------------------------------------------- Compose ---
SEQ_RE = re.compile(r'^\s*((?:<[^>]+>\s*)+):\s*"((?:[^"\\]|\\.)*)"')


def unescape(s):
    return re.sub(r'\\(.)', lambda m: {'n': '\n'}.get(m.group(1), m.group(1)), s)


def load_compose():
    """Return list of (tuple_of_keysyms, result_string); Multi_key sequences dropped."""
    multi = lib.xkb_keysym_from_name(b'Multi_key', 0)
    seqs, n_multi, n_unknown = [], 0, 0
    for line in COMPOSE.read_text(encoding='utf-8').splitlines():
        m = SEQ_RE.match(line)
        if not m:
            continue
        names = re.findall(r'<([^>]+)>', m.group(1))
        kss = tuple(lib.xkb_keysym_from_name(n.encode(), 0) for n in names)
        if 0 in kss:
            n_unknown += 1
            continue
        if multi in kss:
            n_multi += 1
            continue
        seqs.append((kss, unescape(m.group(2))))
    return seqs, n_multi, n_unknown


# ---------------------------------------------------------------- layouts ---
def load_registry():
    root = ET.parse(RULES_XML).getroot()
    out = []
    for lay in root.iter('layout'):
        ci = lay.find('configItem')
        name = ci.findtext('name')
        desc = ci.findtext('description')
        langs = [e.text for e in ci.findall('languageList/iso639Id')]
        out.append((name, '', desc, langs))
        for var in lay.findall('variantList/variant'):
            vci = var.find('configItem')
            vlangs = [e.text for e in vci.findall('languageList/iso639Id')] or langs
            out.append((name, vci.findtext('name'), vci.findtext('description'), vlangs))
    return out


def popcount(x):
    return bin(x).count('1')


def compile_layout(layout, variant):
    """Return dict keysym -> (min keystroke cost, key description), or None."""
    names = RuleNames(b'evdev', b'pc105', layout.encode(), variant.encode(), b'')
    km = lib.xkb_keymap_new_from_names(CTX, ctypes.byref(names), 0)
    if not km:
        return None
    try:
        lo, hi = lib.xkb_keymap_min_keycode(km), lib.xkb_keymap_max_keycode(km)
        # Which real modifier bits can a user actually activate? Press each key
        # alone in a fresh state and record the resulting effective modifiers.
        kname = {kc: (lib.xkb_keymap_key_get_name(km, kc) or b'').decode()
                 for kc in range(lo, hi + 1)}
        reach, bitkey = 0, {}
        for kc in range(lo, hi + 1):
            if kname[kc] not in MOD_KEYS:
                continue
            st = lib.xkb_state_new(km)
            lib.xkb_state_update_key(st, kc, 1)
            m = lib.xkb_state_serialize_mods(st, XKB_STATE_MODS_EFFECTIVE)
            lib.xkb_state_unref(st)
            reach |= m
            for b in range(32):
                if m >> b & 1:
                    bitkey.setdefault(b, kname[kc])
        nmods = lib.xkb_keymap_num_mods(km)

        def mdesc(mk):
            parts = []
            for b in range(32):
                if mk >> b & 1:
                    nm_ = (lib.xkb_keymap_mod_get_name(km, b) or b'?').decode() if b < nmods else '?'
                    if nm_ in ('Shift', 'Control', 'Lock'):
                        parts.append({'Control': 'Ctrl', 'Lock': 'CapsLock'}.get(nm_, nm_))
                    else:
                        nice = {'Mod5': 'AltGr', 'Mod3': 'Level5', 'Mod1': 'Alt'}.get(nm_, nm_)
                        parts.append(f'{nice}[{bitkey.get(b, "?")}]')
            return '+'.join(parts)
        costs = {}
        syms_p = ctypes.POINTER(u32)()
        masks = (u32 * 64)()
        for kc in range(lo, hi + 1):
            if kname[kc] not in CHAR_KEYS or lib.xkb_keymap_num_layouts_for_key(km, kc) == 0:
                continue
            for lvl in range(lib.xkb_keymap_num_levels_for_key(km, kc, 0)):
                n = lib.xkb_keymap_key_get_syms_by_level(km, kc, 0, lvl, ctypes.byref(syms_p))
                if n <= 0:
                    continue
                nm = lib.xkb_keymap_key_get_mods_for_level(km, kc, 0, lvl, masks, 64)
                best, bmask = None, 0
                for i in range(nm):
                    mk = masks[i]
                    if mk & ~reach:
                        continue
                    c = 1 + popcount(mk)  # Lock (caps layer) counts as Shift-equivalent
                    if best is None or c < best:
                        best, bmask = c, mk
                if best is None:
                    continue
                md = mdesc(bmask)
                desc = (md + '+' if md else '') + f'<{kname[kc]}>'
                for j in range(n):
                    ks = syms_p[j]
                    if ks and (ks not in costs or best < costs[ks][0]):
                        costs[ks] = (best, desc)
        return costs
    finally:
        lib.xkb_keymap_unref(km)


def producible(costs, compose, dead_syms):
    """NFD string -> (min cost, description) for a layout."""
    out = {}
    singles = {kss[0]: res for kss, res in compose if len(kss) == 1}

    def add(s, c, d):
        s = unicodedata.normalize('NFD', s)
        if s and (s not in out or c < out[s][0]):
            out[s] = (c, d)

    for ks, (c, d) in costs.items():
        if ks in dead_syms:
            continue
        s = singles.get(ks) or keysym_utf8(ks)
        if s:
            add(s, c, d)
    for kss, res in compose:
        if len(kss) < 2 or kss[0] not in dead_syms:
            continue  # only dead-key-initiated sequences are reachable
        tot, parts = 0, []
        for ks in kss:
            if ks not in costs:
                break
            tot += costs[ks][0]
            nm = keysym_name(ks)
            parts.append(f'{nm}({costs[ks][1]})' if nm.startswith('dead_') else costs[ks][1])
        else:
            add(res, tot, ' , '.join(parts))
    return out


_COMPOSE_CACHE = None


def _compose():
    global _COMPOSE_CACHE
    if _COMPOSE_CACHE is None:
        compose, n_multi, n_unknown = load_compose()
        dead = {ks for kss, _ in compose for ks in kss if keysym_name(ks).startswith('dead_')}
        _COMPOSE_CACHE = (compose, dead, n_multi, n_unknown)
    return _COMPOSE_CACHE


def load_layout(layout, variant=''):
    """{NFD producible string: (cost, key description)} for an xkb layout(variant).

    Raises ValueError if libxkbcommon cannot compile the layout."""
    compose, dead, _, _ = _compose()
    costs = compile_layout(layout, variant or '')
    if costs is None:
        raise ValueError(f'cannot compile {layout}({variant})')
    return producible(costs, compose, dead)


# --------------------------------------------------------------- language ---
def lang_key(code):
    if code == 'hbs':
        return 'sh'
    try:
        return langcodes.standardize_tag(code, macro=True).split('-')[0]
    except Exception:
        return code


def lang_match(layout_code, flores_lang):
    a, b = lang_key(layout_code), lang_key(flores_lang)
    if a in ('und', 'zxx', 'mul'):
        return False
    return a == b or MACROLANGUAGES.get(b) == a or MACROLANGUAGES.get(a) == b


# --------------------------------------------------------------------- DP ---
def counted(ch):
    return not ch.isspace() and not ('0' <= ch <= '9')


def is_letter(ch):
    return unicodedata.category(ch)[0] in 'LM'


class Text:
    """NFD text of one FLORES language with per-character counting classes.

    Classification is per position (occurrence), not per character:
    own:    Script_Extensions contains the language's script; or gc=M* with
            Script=Inherited attached to an own-script base (marks on foreign-
            script bases are ignored). Counts in cov_letters (if L*/M*) and cov_all.
    common: Script=Common; counts in cov_all only where the layout types it.
    other positions (foreign scripts, ZW(N)J, digits, ...) are ignored."""

    def __init__(self, code):
        raw = (ROOT / 'data' / 'text' / f'{code}.txt').read_text(encoding='utf-8')
        nfd = unicodedata.normalize('NFD', raw)
        self.code = code
        self.script = code.split('_')[1]
        scripts = SCRIPT_MAP.get(code.split('_')[1], [code.split('_')[1]])
        own_re = regex.compile('|'.join(rf'\p{{scx={sc}}}' for sc in scripts)
                               + r'|(?=\p{sc=Zinh})\p{M}')
        com_re = regex.compile(r'\p{sc=Zyyy}')
        self.own_re = regex.compile('|'.join(rf'\p{{scx={sc}}}' for sc in scripts))
        inh_re = regex.compile(r'(?=\p{sc=Zinh})\p{M}')
        own_cache, com_cache = {}, {}

        def is_own(c):
            if c not in own_cache:
                own_cache[c] = bool(own_re.match(c))
            return own_cache[c]

        self.tokens = Counter(nfd.split())
        self.chars = Counter()            # all characters (for bounds)
        self.cls = {}                     # token -> tuple of class per position
        own_n, com_n = Counter(), Counter()
        for t, n in self.tokens.items():
            cl, base_own = [], False
            for ch in t:
                self.chars[ch] += n
                if not counted(ch):
                    c = 0
                elif inh_re.match(ch):
                    c = 1 if base_own else 0
                elif is_own(ch):
                    c = 1
                else:
                    if ch not in com_cache:
                        com_cache[ch] = bool(com_re.match(ch))
                    c = 2 if com_cache[ch] else 0
                if unicodedata.category(ch)[0] != 'M':
                    base_own = c == 1
                cl.append(c)
                if c == 1:
                    own_n[ch] += n
                elif c == 2:
                    com_n[ch] += n
            self.cls[t] = tuple(cl)
        self.own_n, self.com_n = own_n, com_n
        self.own = set(own_n)
        self.common = set(com_n)
        self.scope = self.own | self.common
        self.letters = {c for c in self.own if is_letter(c)}
        self.core = {c for c in self.letters if own_n[c] >= CORE_MIN}
        self.tot_own = sum(own_n.values())
        self.tot_let = sum(own_n[c] for c in self.letters)
        self.tot_core = sum(own_n[c] for c in self.core)
        self.tot_common = sum(com_n.values())


_TEXT_CACHE = {}


def get_text(code):
    if code not in _TEXT_CACHE:
        _TEXT_CACHE[code] = Text(code)
    return _TEXT_CACHE[code]


def is_mark(ch):
    return unicodedata.category(ch)[0] == 'M'


def _ms_sub(small, big):
    """Multiset inclusion for small tuples; returns big - small or None."""
    rest = list(big)
    for m in small:
        try:
            rest.remove(m)
        except ValueError:
            return None
    return tuple(rest)


class Prod:
    """Producible strings of one layout, prepared for the covering DP.

    d:        {nfd_string: cost}
    base_idx: base char -> [(sorted marks tuple, cost)] for strings that are one
              non-mark char followed only by combining marks (incl. no marks)
    mark_only: [(sorted marks tuple, cost)] for strings made only of marks"""

    def __init__(self, d):
        self.d = d
        self.lmax = max((len(s) for s in d), default=1)
        self.base_idx, self.mark_only = {}, []
        for s, c in d.items():
            if all(is_mark(ch) for ch in s):
                self.mark_only.append((tuple(sorted(s)), c))
            elif not is_mark(s[0]) and all(is_mark(ch) for ch in s[1:]):
                self.base_idx.setdefault(s[0], []).append((tuple(sorted(s[1:])), c))
        self._cover, self._cluster = {}, {}

    def cover(self, rest):
        """Cheapest way to type the mark multiset `rest` with mark-only strings.
        Returns (cost, [untypeable marks]); minimizes untypeables first."""
        if not rest:
            return 0, []
        r = self._cover.get(rest)
        if r is not None:
            return r
        c0, u0 = self.cover(rest[1:])
        best = (c0, [rest[0]] + u0)
        bkey = best[0] + PENALTY * len(best[1])
        for q, cq in self.mark_only:
            if rest[0] not in q:
                continue
            rem = _ms_sub(q, rest)
            if rem is None:
                continue
            c1, u1 = self.cover(rem)
            k = cq + c1 + PENALTY * len(u1)
            if k < bkey:
                best, bkey = (cq + c1, u1), k
        self._cover[rest] = best
        return best

    def cluster(self, base, marks):
        """Type grapheme cluster base+marks (marks: sorted tuple), mark order ignored.
        Returns (cost, [untypeable marks]) or None if the base is not producible."""
        key = (base, marks)
        if key in self._cluster:
            return self._cluster[key]
        best, bkey = None, None
        for pm, cp in self.base_idx.get(base, ()):
            rest = _ms_sub(pm, marks)
            if rest is None:
                continue
            c1, u1 = self.cover(rest)
            k = cp + c1 + PENALTY * len(u1)
            if bkey is None or k < bkey:
                best, bkey = (cp + c1, u1), k
        self._cluster[key] = best
        return best


def solve_token(tok, P):
    n = len(tok)
    d, lmax = P.d, P.lmax
    INF = float('inf')
    best = [INF] * (n + 1)
    back = [None] * (n + 1)
    best[0] = 0
    marks = [is_mark(ch) for ch in tok]
    for i in range(n):
        b = best[i]
        if b == INF:
            continue
        # skip as untypeable
        if b + PENALTY < best[i + 1]:
            best[i + 1] = b + PENALTY
            back[i + 1] = (i, None, None)
        for k in range(1, min(lmax, n - i) + 1):
            c = d.get(tok[i:i + k])
            if c is not None and b + c < best[i + k]:
                best[i + k] = b + c
                back[i + k] = (i, c, None)
        # whole grapheme cluster, combining-mark order ignored (canonical reordering)
        if not marks[i] and i + 1 < n and marks[i + 1]:
            j = i + 1
            while j < n and marks[j]:
                j += 1
            r = P.cluster(tok[i], tuple(sorted(tok[i + 1:j])))
            if r is not None:
                c, um = r
                tot = b + c + PENALTY * len(um)
                if tot < best[j]:
                    best[j] = tot
                    back[j] = (i, c, um)
    # backtrack
    unt, segs = [], []
    j = n
    while j > 0:
        i, c, um = back[j]
        if c is None:
            unt.append(i)
        else:
            segs.append((tok[i:j], c))
            if um:
                used = set()
                for m in um:
                    for q in range(i + 1, j):
                        if q not in used and tok[q] == m:
                            used.add(q)
                            unt.append(q)
                            break
        j = i
    return unt, segs


def _eval_text(text, P):
    """Run the covering DP over a Text with a Prod."""
    unt = Counter()      # own-script untypeable occurrences
    u_com = 0
    cost = 0
    scope = text.scope
    for tok, cnt in text.tokens.items():
        u, segs = solve_token(tok, P)
        cl = text.cls[tok]
        for sub, c in segs:
            # keystrokes count only for segments that type an in-scope character
            if any(ch in scope for ch in sub):
                cost += c * cnt
        for i in u:
            if cl[i] == 1:
                unt[tok[i]] += cnt
            elif cl[i] == 2:
                u_com += cnt
    u_own = sum(unt.values())
    u_let = sum(n for c, n in unt.items() if c in text.letters)
    u_core = sum(n for c, n in unt.items() if c in text.core)
    typed_common = text.tot_common - u_com
    den_all = text.tot_own + typed_common
    typed = den_all - u_own
    return {
        'cov_letters': round(1 - u_let / text.tot_let, 6) if text.tot_let else 1.0,
        'cov_letters_core': round(1 - u_core / text.tot_core, 6) if text.tot_core else 1.0,
        'cov_all': round(1 - u_own / den_all, 6) if den_all else 1.0,
        'kpc': round(cost / typed, 4) if typed else None,
        'untypeable': [[c, n] for c, n in
                       sorted(unt.items(), key=lambda x: (-x[1], x[0]))[:15]],
    }


def evaluate(code, producible):
    """Evaluate a layout given as {string: cost} or {string: (cost, desc)} on FLORES `code`."""
    prod = {}
    for s, v in producible.items():
        c = v[0] if isinstance(v, (tuple, list)) else v
        s = unicodedata.normalize('NFD', s)
        if s and (s not in prod or c < prod[s]):
            prod[s] = c
    return _eval_text(get_text(code), Prod(prod))


class LayoutInfo:
    def __init__(self, label, prod_desc):
        self.label = label
        self.prod_desc = prod_desc
        prod = {s: v[0] for s, v in prod_desc.items()}
        self.prod = prod
        self.P = Prod(prod)
        self._script = {}
        self.charset = set()
        self.mincpp = {}
        for s, c in prod.items():
            per = c / len(s)
            for ch in s:
                self.charset.add(ch)
                if per < self.mincpp.get(ch, 99):
                    self.mincpp[ch] = per

    def script_share(self, text):
        """Share of the layout's cheap (cost <= 2) single-letter outputs in the text's script."""
        key = text.code.split('_')[1]
        if key not in self._script:
            lets = [s for s, c in self.prod.items() if len(s) == 1 and c <= 2
                    and unicodedata.category(s)[0] == 'L']
            own = sum(1 for s in lets if text.own_re.match(s))
            self._script[key] = own / len(lets) if lets else 0.0
        return self._script[key]

    def bounds(self, text):
        """Upper bound on cov_letters, and approximate lower bound on kpc."""
        ub_let = sum(text.own_n[c] for c in text.letters if c in self.charset)
        ub = ub_let / text.tot_let if text.tot_let else 1.0
        occ = text.own_n + text.com_n
        num = sum(occ[c] * self.mincpp[c] for c in text.scope if c in self.charset)
        den = sum(occ[c] for c in text.scope if c in self.charset)
        return ub, (num / den if den else 99)


def pick_best(text, infos):
    """Exact best (max cov_letters, then min kpc) with bound-based pruning."""
    cand = []
    for li in infos:
        ub, lb = li.bounds(text)
        cand.append((-ub, lb, li))
    cand.sort(key=lambda x: (x[0], x[1]))
    best, best_li, n_eval = None, None, 0
    for negub, lb, li in cand:
        ub = -negub
        if best is not None:
            if ub < best['cov_letters'] - 1e-12:
                break
            if lb >= (best['kpc'] or 99) - 1e-9 and ub <= best['cov_letters'] + 1e-12:
                continue
        r = _eval_text(text, li.P)
        n_eval += 1
        key = (r['cov_letters'], -(r['kpc'] or 99))
        if best is None or key > (best['cov_letters'], -(best['kpc'] or 99)):
            best, best_li = r, li
    if best is None:
        return None
    out = {'layout': best_li.label}
    out.update(best)
    return out


# ------------------------------------------------------------------- main ---
def main():
    t0 = time.time()
    OUT.mkdir(parents=True, exist_ok=True)
    compose, dead_syms, n_multi, n_unknown = _compose()
    reg = load_registry()
    langs_meta = json.load(open(ROOT / 'data' / 'langs_summary.json'))
    codes = [m['code'] for m in langs_meta]
    names = {m['code']: m['name'] for m in langs_meta}

    infos, failed = [], []
    for layout, variant, desc, isos in reg:
        label = f'{layout}({variant})' if variant else layout
        costs = compile_layout(layout, variant)
        if costs is None:
            failed.append(label)
            continue
        prod = producible(costs, compose, dead_syms)
        li = LayoutInfo(label, prod)
        li.isos = isos
        li.desc = desc
        li.n_dead = sum(1 for ks in costs if ks in dead_syms)
        li.flores = [c for c in codes if any(lang_match(i, c.split('_')[0]) for i in isos)]
        infos.append(li)
    print(f'compiled {len(infos)} layouts ({len(failed)} failed) in {time.time()-t0:.0f}s',
          file=sys.stderr)

    # LAYOUTS.md
    with open(OUT / 'LAYOUTS.md', 'w') as f:
        f.write('# linux-xkb layouts\n\n')
        f.write(f'xkeyboard-config layouts and variants from `{RULES_XML}`, compiled with '
                'libxkbcommon (rules evdev, model pc105, no options). '
                f'{len(infos)} compiled; {len(failed)} failed.\n\n')
        f.write('Columns: layout(variant) | description | iso639Id (variants inherit the '
                'layout list when they have none) | FLORES codes matched | producible strings '
                '(incl. dead-key compose results) | dead keys\n\n')
        f.write('| layout | description | iso639 | FLORES | strings | dead |\n|---|---|---|---|---|---|\n')
        for li in infos:
            f.write(f'| `{li.label}` | {li.desc} | {" ".join(li.isos)} | '
                    f'{" ".join(li.flores)} | {len(li.prod)} | {li.n_dead} |\n')
        if failed:
            f.write('\nFailed to compile: ' + ', '.join(f'`{x}`' for x in failed) + '\n')

    by_label = {li.label: li for li in infos}
    for i, code in enumerate(codes):
        if '--resume' in sys.argv and (OUT / f'{code}.json').exists():
            continue
        text = get_text(code)
        # language match AND (script match OR types >= 50% of own-script letters)
        lang_infos = [li for li in infos if code in li.flores]
        native_infos = []
        for li in lang_infos:
            if li.script_share(text) > 0.5:
                native_infos.append(li)
            elif li.bounds(text)[0] >= 0.5 and _eval_text(text, li.P)['cov_letters'] >= 0.5:
                native_infos.append(li)
        native = pick_best(text, native_infos) if native_infos else None
        if native:
            native['n_native_layouts'] = len(native_infos)
        anyb = pick_best(text, infos)
        anyb['n_native_layouts'] = len(native_infos)
        res = {'code': code, 'platform': PLATFORM, 'ime_required': code in IME_REQUIRED,
               'native': native, 'any': anyb,
               'native_excluded_by_script': sorted(li.label for li in lang_infos
                                                   if li not in native_infos)}
        with open(OUT / f'{code}.json', 'w') as f:
            json.dump(res, f, ensure_ascii=False, indent=1)
        _TEXT_CACHE.pop(code, None)
        print(f'[{i+1}/{len(codes)}] {code} native={native and native["layout"]} '
              f'{native and native["cov_letters"]} any={anyb["layout"]} {anyb["cov_letters"]} '
              f'({time.time()-t0:.0f}s)', file=sys.stderr, flush=True)

    # extra fixed-layout sanity evaluations
    sanity = []
    for code, lab in [('eng_Latn', 'us'), ('fra_Latn', 'fr'), ('vie_Latn', 'vn'),
                      ('yor_Latn', 'ng(yoruba)'), ('hin_Deva', 'in(bolnagri)'),
                      ('hin_Deva', 'in'), ('tha_Thai', 'th'), ('lao_Laoo', 'la'),
                      ('jav_Latn', 'id(javanese)'), ('jav_Latn', 'us')]:
        if lab not in by_label:
            sanity.append((code, lab, None))
            continue
        li = by_label[lab]
        sanity.append((code, lab, _eval_text(get_text(code), li.P)))
    json.dump({'sanity': sanity, 'n_layouts': len(infos), 'failed': failed,
               'compose_multi_dropped': n_multi, 'compose_unknown': n_unknown,
               'compose_kept': len(compose), 'names': names},
              open(OUT / '_meta.txt', 'w'), ensure_ascii=False, indent=1)
    print(f'done in {time.time()-t0:.0f}s', file=sys.stderr)


def fmt_unt(unt, k=8):
    return ' '.join(f'`{c}` U+{ord(c):04X}×{n}' for c, n in unt[:k]) or '-'


def summarize():
    meta = json.load(open(OUT / '_meta.txt'))
    names = meta['names']
    allres = [json.load(open(p)) for p in sorted(OUT.glob('*_*.json'))]
    ime = [r for r in allres if r.get('ime_required')]
    res = [r for r in allres if not r.get('ime_required')]
    n = len(res)
    nat = [r for r in res if r['native']]

    def cnt(pred, key='cov_letters'):
        return sum(1 for r in nat if pred(r['native'][key]))

    any_lt98 = [r for r in res if r['any']['cov_letters'] < 0.98]
    L = ['# linux-xkb summary\n']
    L.append(f'Platform `linux-xkb`: {meta["n_layouts"]} xkeyboard-config layouts+variants '
             '(evdev.xml, xkeyboard-config 2.48, libxkbcommon 1.13.2), dead keys resolved via the '
             f'en_US.UTF-8 Compose table ({meta["compose_kept"]} non-Multi_key sequences kept, '
             f'{meta["compose_multi_dropped"]} Multi_key sequences excluded). Protocol: BENCH.md v1 '
             'plus the coordinator corrections: only the language\'s own script (Script_Extensions) '
             'and inherited combining marks count; Script=Common characters count in `cov_all` only '
             'where typed; IME languages reported separately.\n')
    L.append(f'Counts below are over the {n} non-IME languages '
             f'({len(allres)} total minus {len(ime)} IME languages).\n')
    L.append('| measure | languages |\n|---|---|')
    L.append(f'| have >=1 native layout (ISO 639 match in evdev.xml) | {len(nat)} / {n} |')
    L.append(f'| no native layout | {n - len(nat)} |')
    L.append(f'| native cov_letters >= 0.999 | {cnt(lambda c: c >= 0.999)} |')
    L.append(f'| native cov_letters >= 0.98 | {cnt(lambda c: c >= 0.98)} |')
    L.append(f'| native cov_letters < 0.9 | {cnt(lambda c: c < 0.9)} |')
    L.append(f'| native cov_letters_core >= 0.999 (chars seen >= {CORE_MIN} times) | '
             f'{cnt(lambda c: c >= 0.999, "cov_letters_core")} |')
    L.append(f'| best "any" layout cov_letters >= 0.999 | '
             f'{sum(1 for r in res if r["any"]["cov_letters"] >= 0.999)} / {n} |')
    L.append(f'| best "any" layout cov_letters < 0.98 (cannot reach 0.98 on any layout) | '
             f'{len(any_lt98)} / {n} |')
    L.append('')
    L.append('Coverage is over NFD code points (see linux-xkb/NOTES.md), so a missing precomposed '
             'letter shows up as its missing combining mark.\n')

    L.append('## Worst languages (best "any" layout)\n')
    L.append('| code | name | native layout | native cov_L | any layout | any cov_L | cov_L core | kpc | top untypeable (any) |')
    L.append('|---|---|---|---|---|---|---|---|---|')
    for r in sorted(res, key=lambda r: (r['any']['cov_letters'], r['code']))[:30]:
        a, nv = r['any'], r['native']
        L.append(f'| {r["code"]} | {names.get(r["code"], "")} | {nv["layout"] if nv else "-"} | '
                 f'{nv["cov_letters"] if nv else "-"} | {a["layout"]} | {a["cov_letters"]} | '
                 f'{a["cov_letters_core"]} | {a["kpc"]} | {fmt_unt(a["untypeable"])} |')
    L.append('')
    L.append('## Worst native layouts\n')
    L.append('| code | name | native layout | cov_L | cov_L core | cov_all | top untypeable |\n|---|---|---|---|---|---|---|')
    for r in sorted(nat, key=lambda r: (r['native']['cov_letters'], r['code']))[:30]:
        nv = r['native']
        L.append(f'| {r["code"]} | {names.get(r["code"], "")} | {nv["layout"]} | {nv["cov_letters"]} | '
                 f'{nv["cov_letters_core"]} | {nv["cov_all"]} | {fmt_unt(nv["untypeable"], 6)} |')
    L.append('')
    L.append('## Languages with no native layout\n')
    L.append('| code | name | best any layout | cov_L | kpc | top untypeable |\n|---|---|---|---|---|---|')
    for r in sorted((r for r in res if not r['native']), key=lambda r: (r['any']['cov_letters'], r['code'])):
        a = r['any']
        L.append(f'| {r["code"]} | {names.get(r["code"], "")} | {a["layout"]} | {a["cov_letters"]} | '
                 f'{a["kpc"]} | {fmt_unt(a["untypeable"], 5)} |')
    L.append('')
    L.append('## IME languages (excluded from the counts above)\n')
    L.append('Linux users type these through IBus/Fcitx input methods, which XKB data does not '
             'model; the XKB-only numbers are shown for completeness.\n')
    L.append('| code | name | native layout | native cov_L | any layout | any cov_L | top untypeable (native or any) |')
    L.append('|---|---|---|---|---|---|---|')
    for r in sorted(ime, key=lambda r: r['code']):
        a, nv = r['any'], r['native']
        L.append(f'| {r["code"]} | {names.get(r["code"], "")} | {nv["layout"] if nv else "-"} | '
                 f'{nv["cov_letters"] if nv else "-"} | {a["layout"]} | {a["cov_letters"]} | '
                 f'{fmt_unt((nv or a)["untypeable"], 5)} |')
    L.append('')
    L.append('## Sanity checks (fixed layout)\n')
    L.append('| text | layout | cov_letters | cov_core | cov_all | kpc | top untypeable |\n|---|---|---|---|---|---|---|')
    for code, lab, e in meta['sanity']:
        if e is None:
            L.append(f'| {code} | {lab} | layout not present | | | | |')
        else:
            L.append(f'| {code} | {lab} | {e["cov_letters"]} | {e["cov_letters_core"]} | {e["cov_all"]} | '
                     f'{e["kpc"]} | {fmt_unt(e["untypeable"], 6)} |')
    L.append('')
    L.append('## All languages\n')
    L.append('| code | IME | native layout | n_native | cov_L | cov_L core | cov_all | kpc | any layout | cov_L | kpc |')
    L.append('|---|---|---|---|---|---|---|---|---|---|---|')
    for r in sorted(allres, key=lambda r: r['code']):
        a, nv = r['any'], r['native']
        nvs = (f'{nv["layout"]} | {nv["n_native_layouts"]} | {nv["cov_letters"]} | '
               f'{nv["cov_letters_core"]} | {nv["cov_all"]} | {nv["kpc"]}' if nv else '- | 0 | - | - | - | -')
        L.append(f'| {r["code"]} | {"yes" if r.get("ime_required") else ""} | {nvs} | {a["layout"]} | '
                 f'{a["cov_letters"]} | {a["kpc"]} |')
    (ROOT / 'results' / 'SUMMARY_xkb.md').write_text('\n'.join(L) + '\n', encoding='utf-8')


if __name__ == '__main__':
    if '--summary' in sys.argv:
        summarize()
    else:
        main()
        summarize()
