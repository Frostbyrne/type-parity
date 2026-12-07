"""For every non-IME language whose best Linux XKB layout types < 99.9% of its letters, generate a completed layout
(base + AltGr additions), verify coverage with the same DP, and check the XKB file compiles with xkbcli."""
import json, os, re, subprocess, sys, unicodedata, tempfile
sys.path.insert(0, os.path.dirname(__file__))
import xkb_eval as X
from genlayout import assign, xkb_symbols

OUT = 'layouts/xkb'
os.makedirs(OUT, exist_ok=True)
IME = {'zho_Hans', 'zho_Hant', 'yue_Hant', 'jpn_Jpan', 'kor_Hang', 'amh_Ethi', 'tir_Ethi'}


def base_levels(layout, variant):
    """{iso_key: [l1, l2]} keysym names, from xkbcli compile-keymap."""
    args = ['xkbcli', 'compile-keymap', '--layout', layout] + (['--variant', variant] if variant else [])
    km = subprocess.run(args, capture_output=True, text=True).stdout
    sym = km[km.find('xkb_symbols'):]
    lv = {}
    for m in re.finditer(r'key <(\w+)>\s*\{([^}]*)\}', sym):
        k, body = m.group(1), m.group(2)
        g = re.search(r'\[([^\]]*)\]', body)
        if not g: continue
        syms = [s.strip() for s in g.group(1).split(',')]
        lv[k] = (syms + ['NoSymbol', 'NoSymbol'])[:2]
    return lv


def level1_chars(levels):
    out = {}
    for k, (l1, _) in levels.items():
        ks = X.lib.xkb_keysym_from_name(l1.encode(), 0)
        out[k] = X.keysym_utf8(ks) if ks else None
    return out


def compiles(path, name):
    with tempfile.TemporaryDirectory() as d:
        os.makedirs(f'{d}/symbols'); subprocess.run(['cp', path, f'{d}/symbols/tp'])
        r = subprocess.run(['xkbcli', 'compile-keymap', '--include', d, '--include-defaults', '--layout', 'tp', '--variant', name],
                           capture_output=True, text=True)
        return r.returncode == 0 and 'xkb_symbols' in r.stdout


def main(codes):
    report = {}
    for code in codes:
        if code in IME: continue
        f = f'results/linux-xkb/{code}.json'
        if not os.path.exists(f): continue
        r = json.load(open(f))
        best = r['native'] if r.get('native') and r['native']['cov_letters'] >= (r['any']['cov_letters'] - 0.02) else r['any']
        if not [1 for ch, n in best['untypeable'] if unicodedata.category(ch)[0] in 'LM' and n >= 5]: continue
        lay = best['layout']; m = re.match(r'([\w-]+)(?:\(([^)]*)\))?', lay); layout, variant = m.group(1), m.group(2) or ''
        prod = {s: (c if isinstance(c, (int, float)) else c[0]) for s, c in X.load_layout(layout, variant).items()}
        levels = base_levels(layout, variant)
        l1 = level1_chars(levels)
        slots = {}
        for it in range(4):
            ev = X.evaluate(code, {**prod, **extra(slots)})
            miss = [(ch, n) for ch, n in ev['untypeable'] if unicodedata.category(ch)[0] in 'LM' and n >= 5]
            if not miss: break
            already = {c for v in slots.values() for c in v if c}
            new = [(c, n) for c, n in miss if c not in already]
            if not new: break
            more, unplaced = assign(new, {k: v for k, v in l1.items() if k not in slots})
            slots.update(more)
        ev = X.evaluate(code, {**prod, **extra(slots)})
        name = code.lower()
        path = f'{OUT}/{code}.xkb'
        open(path, 'w').write(xkb_symbols(name, f'{code} completed from {lay}', layout, variant, slots, levels))
        ok = compiles(path, name)
        report[code] = {'base': lay, 'base_cov': best['cov_letters'], 'new_cov': ev['cov_letters'], 'base_kpc': best['kpc'], 'new_kpc': ev['kpc'],
                        'added': sum(1 for v in slots.values() for c in v if c), 'compiles': ok,
                        'still_untypeable': ev['untypeable'][:5]}
        print(code, lay, f"{best['cov_letters']:.3f} -> {ev['cov_letters']:.3f}", 'added', report[code]['added'], 'compiles', ok, flush=True)
    json.dump(report, open('results/generated_layouts.json', 'w'), ensure_ascii=False, indent=1)


def extra(slots):
    e = {}
    for k, (l3, l4) in slots.items():
        if l3: e[unicodedata.normalize('NFD', l3)] = min(e.get(l3, 9), 2)
        if l4: e[unicodedata.normalize('NFD', l4)] = min(e.get(l4, 9), 3)
    return e


if __name__ == '__main__':
    main(sys.argv[1:] or sorted(f[:-5] for f in os.listdir('results/linux-xkb') if f.endswith('.json')))
