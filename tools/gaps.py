import unicodedata, collections, json, os, sys
out = {}
for f in sorted(os.listdir('data/text')):
    code = f[:-4]; t = unicodedata.normalize('NFD', open('data/text/' + f).read())
    c = collections.Counter(ch for ch in t if unicodedata.category(ch)[0] in 'LM')
    tot = sum(c.values())
    gap = {ch: n for ch, n in c.items() if not (ch.isascii())}
    out[code] = {'letters': tot, 'gap_frac': sum(gap.values()) / tot, 'gap_chars': len(gap), 'gap': sorted(gap.items(), key=lambda x: -x[1])}
json.dump(out, open('results/gaps.json', 'w'), ensure_ascii=False)
for code in ['eng_Latn', 'yor_Latn', 'vie_Latn', 'hau_Latn', 'ibo_Latn', 'ewe_Latn', 'hin_Deva', 'amh_Ethi', 'zho_Hans']:
    g = out[code]; print(code, round(g['gap_frac'], 3), g['gap_chars'], ''.join(ch for ch, _ in g['gap'][:25]))
print('max gap chars (non-CJK):', sorted(((v['gap_chars'], k) for k, v in out.items() if not k.endswith(('Hans', 'Hant', 'Jpan'))), reverse=True)[:6])
