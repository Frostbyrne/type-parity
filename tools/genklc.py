"""Generate Microsoft Keyboard Layout Creator (.klc) sources: US QWERTY + the language's missing characters on
AltGr (Ctrl+Alt) / Shift+AltGr, placed by genlayout.assign(). Verified with the XKB evaluator's DP using the
identical producible set (US + additions)."""
import json, os, sys, unicodedata
sys.path.insert(0, os.path.dirname(__file__))
import xkb_eval as X
from genlayout import assign

# (scancode, VK, cap, base, shift, ISO key)
US = [('29', 'OEM_3', '0', '`', '~', 'TLDE'), ('02', '1', '0', '1', '!', 'AE01'), ('03', '2', '0', '2', '@', 'AE02'),
      ('04', '3', '0', '3', '#', 'AE03'), ('05', '4', '0', '4', '$', 'AE04'), ('06', '5', '0', '5', '%', 'AE05'),
      ('07', '6', '0', '6', '^', 'AE06'), ('08', '7', '0', '7', '&', 'AE07'), ('09', '8', '0', '8', '*', 'AE08'),
      ('0a', '9', '0', '9', '(', 'AE09'), ('0b', '0', '0', '0', ')', 'AE10'), ('0c', 'OEM_MINUS', '0', '-', '_', 'AE11'),
      ('0d', 'OEM_PLUS', '0', '=', '+', 'AE12')]
US += [(sc, c.upper(), '1', c, c.upper(), f'AD{i+1:02d}') for i, (sc, c) in enumerate(zip(['10', '11', '12', '13', '14', '15', '16', '17', '18', '19'], 'qwertyuiop'))]
US += [('1a', 'OEM_4', '0', '[', '{', 'AD11'), ('1b', 'OEM_6', '0', ']', '}', 'AD12')]
US += [(sc, c.upper(), '1', c, c.upper(), f'AC{i+1:02d}') for i, (sc, c) in enumerate(zip(['1e', '1f', '20', '21', '22', '23', '24', '25', '26'], 'asdfghjkl'))]
US += [('27', 'OEM_1', '0', ';', ':', 'AC10'), ('28', 'OEM_7', '0', "'", '"', 'AC11'), ('2b', 'OEM_5', '0', '\\', '|', 'BKSL')]
US += [(sc, c.upper(), '1', c, c.upper(), f'AB{i+1:02d}') for i, (sc, c) in enumerate(zip(['2c', '2d', '2e', '2f', '30', '31', '32'], 'zxcvbnm'))]
US += [('33', 'OEM_COMMA', '0', ',', '<', 'AB08'), ('34', 'OEM_PERIOD', '0', '.', '>', 'AB09'), ('35', 'OEM_2', '0', '/', '?', 'AB10'),
       ('39', 'SPACE', '0', ' ', ' ', 'SPCE')]


def cp(ch):
    if ch is None: return '-1'
    if ch.isascii() and ch.isalnum(): return ch
    return '%04x' % ord(ch)


def klc(code, name, slots):
    kbd = ('kb' + code.split('_')[0])[:8]
    rows = []
    for sc, vk, cap, b, s, iso in US:
        l3, l4 = slots.get(iso, (None, None))
        capv = '1' if cap == '1' else '0'
        if l3 and l3.lower() != l3.upper() and capv == '1': capv = 'SGCap' if False else capv
        rows.append(f'{sc}\t{vk}\t\t{capv}\t{cp(b)}\t{cp(s)}\t-1\t{cp(l3)}\t{cp(l4)}\t// {iso}')
    return '\r\n'.join([
        f'KBD\t{kbd}\t"{name}"', '', 'COPYRIGHT\t"Type Parity, MIT"', '', 'COMPANY\t"Type Parity"', '',
        'LOCALENAME\t"en-US"', '', 'LOCALEID\t"00000409"', '', 'VERSION\t1.0', '',
        'SHIFTSTATE', '', '0\t//Column 4', '1\t//Column 5 : Shft', '2\t//Column 6 :       Ctrl', '6\t//Column 7 :       Ctrl Alt',
        '7\t//Column 8 : Shft  Ctrl Alt', '', 'LAYOUT\t\t;an extra \'@\' at the end is a dead key', '',
        '//SC\tVK_\t\tCap\t0\t1\t2\t6\t7', '//--\t----\t\t----\t----\t----\t----\t----\t----', ''] + rows + ['', 'ENDKBD', ''])


def main(codes):
    os.makedirs('layouts/windows', exist_ok=True)
    base = {s: (c if isinstance(c, (int, float)) else c[0]) for s, c in X.load_layout('us', '').items()}
    l1 = {iso: b for sc, vk, cap, b, s, iso in US}
    rep = {}
    for code in codes:
        slots = {}
        for it in range(10):
            ev = X.evaluate(code, {**base, **extra(slots)})
            miss = [(c, n) for c, n in ev['untypeable'] if unicodedata.category(c)[0] in 'LM' and n >= 5
                    and c not in {x for v in slots.values() for x in v if x}]
            if not miss: break
            slots, _ = assign(miss, {k: v for k, v in l1.items() if k != 'SPCE'}, slots)
        ev = X.evaluate(code, {**base, **extra(slots)})
        name = f'{code} (US + Type Parity)'
        open(f'layouts/windows/{code}.klc', 'w', encoding='utf-16').write(klc(code, name, slots))
        rep[code] = {'cov_letters': ev['cov_letters'], 'cov_core': ev['cov_letters_core'], 'kpc': ev['kpc'],
                     'added': {k: v for k, v in slots.items()}}
        print(code, f"{ev['cov_letters']:.4f}", f"kpc {ev['kpc']:.3f}", 'added', sum(1 for v in slots.values() for c in v if c))
    json.dump(rep, open('results/generated_klc.json', 'w'), ensure_ascii=False, indent=1)


def extra(slots):
    e = {}
    for k, (l3, l4) in slots.items():
        if l3: e[unicodedata.normalize('NFD', l3)] = 2
        if l4: e[unicodedata.normalize('NFD', l4)] = 3
    return e


if __name__ == '__main__':
    main(sys.argv[1:])
