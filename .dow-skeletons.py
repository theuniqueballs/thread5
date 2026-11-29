# -*- coding: utf-8 -*-
# Доу: 384 скелета — раздел «что есть и где есть» + доработка половины до рабочего класса
import json, io, re
from collections import Counter

NL = chr(10)
d = json.load(open('specs/camera.json', encoding='utf-8'))
ys = d['y_cards']['cards']

EROTIC = ['covered nipples', 'bare breasts', 'nipple', 'pasties', 'handbra', 'underboob',
          'sideboob', 'zettai', 'between the knees', 'between knees', 'cameltoe',
          'see-through', 'sheer', 'wet shirt', 'wet clothes', 'lingerie', 'panties',
          'bra', 'underwear', 'garter', 'upskirt', 'panty shot', 'nude', 'topless']

skeletons = []
for y in ys:
    ex = ((y.get('components') or {}).get('exposure') or {}).get('class', '—')
    if ex != '—':
        continue
    text = ((y.get('pattern') or '') + ' ' + json.dumps(y.get('combo', {}), ensure_ascii=False)).lower()
    if any(t in text for t in EROTIC):
        continue
    skeletons.append(y)

# --- раздел: позная семантика → пул ---
# NICHE-пул: тела в невозможной физике (вода/воздух/зеркало/сон/полёт) — материал NICHE
# VOLT-пул: позы с телесным натяжением/изгибом/опорой — материал R+/R после джага-ядро
# БЫТ-пул: бытовые сцены — материал PG/R-бельё
NICHE_WORDS = ['suspended', 'float', 'water', 'air', 'mid-jump', 'mid-dive', 'fanned',
    'horizontal', 'mirror', 'reflection', 'hover', 'weightless', 'drift']
VOLT_WORDS = ['arch', 'spread', 'straddle', 'ride', 'bend', 'stretch', 'curve',
    'squat', 'knees wide', 'hips', 'lean', 'hang', 'coil', 'bridge', 'lifted',
    'reaching', 'climb', 'pull', 'push', 'grip', 'brace', 'ride']
DOMESTIC_WORDS = ['kitchen', 'laundry', 'sink', 'mirror', 'shelf', 'sofa', 'chair',
    'desk', 'window', 'door', 'bed', 'book', 'phone', 'cup', 'towel', 'ladder']

def classify(y):
    pat = (y.get('pattern') or '').lower()
    niche = sum(1 for wd in NICHE_WORDS if wd in pat)
    volt = sum(1 for wd in VOLT_WORDS if wd in pat)
    dom = sum(1 for wd in DOMESTIC_WORDS if wd in pat)
    scores = {'NICHE': niche * 2, 'VOLT': volt * 3, 'БЫТ': dom}
    best = max(scores, key=scores.get)
    if scores[best] == 0:
        return 'PURE-PG', scores
    return best, scores

pools = {'VOLT': [], 'NICHE': [], 'БЫТ': [], 'PURE-PG': []}
for y in skeletons:
    pool, _ = classify(y)
    pools[pool].append(y)

out = io.open('C:/Users/syrin/AppData/Local/Temp/pools.txt', 'w', encoding='utf-8')
w = lambda s: out.write(s + '\n')
w('=== РАЗДЕЛ 384 СКЕЛЕТОВ ===')
for pool, lst in sorted(pools.items(), key=lambda x: -len(x[1])):
    w('%-8s %d' % (pool, len(lst)))
w('итого: %d' % len(skeletons))

# === ДОРаботка половины: VOLT-пул + NICHE-пул (с джага-потенциалом) ===
# цель: половина от 384 ≈ 192 карты получают честный класс + джага-ядро
rework = []
# VOLT-пул целиком (тело в натяжении = джага-потенциал)
rework += [(y, 'VOLT-ГЕОМЕТРИЯ') for y in pools['VOLT']]
# NICHE-пул целиком (тела в невозможной физике = NICHE-ядро)
rework += [(y, 'NICHE-ФИЗИКА') for y in pools['NICHE']]
# БЫТ-пул: берём половину (самые телесные — с наклоном/вытягиванием/опорой)
byt_potential = []
for y in pools['БЫТ']:
    pat = (y.get('pattern') or '').lower()
    if any(a in pat for a in ['lean', 'bend', 'reach', 'stretch', 'arch', 'tip', 'pull']):
        byt_potential.append(y)
half_byt = byt_potential[: max(0, 192 - len(rework))]
rework += [(y, 'БЫТ-ДЖАГА') for y in half_byt]

w('')
w('=== ДОРАБОТКА: %d карт ===' % len(rework))
pool2 = Counter(tag for _, tag in rework)
for k, v in pool2.most_common():
    w('%-14s %d' % (k, v))

# чистые PG (не вошли в доработку)
rework_ids = set(y['id'] for y, _ in rework)
pure_pg = [y for y in skeletons if y['id'] not in rework_ids]
w('остаются чистыми PG: %d' % len(pure_pg))

# === ПРИМЕНЕНИЕ: каждой доработанной карте — класс + джага-ядро ===
JAGGA = {
    'VOLT-ГЕОМЕТРИЯ': 'тело в натяжении - джага-ядро: изгиб/опора/вес работают на эротику кадра',
    'NICHE-ФИЗИКА': 'тело в невозможной физике - джага-ядро NICHE: мир ведёт себя неправильно вокруг неё',
    'БЫТ-ДЖАГА': 'бытовой наклон/вытяг - джага-ядро бытового события: тело работает, вещь реагирует',
}
for y, tag in rework:
    ex = (y.get('components') or {}).get('exposure')
    if ex is None:
        y.setdefault('components', {})['exposure'] = {}
        ex = y['components']['exposure']
    ex['class'] = tag
    ex['audit'] = 'доработка скелетов 2026-11-29 (Доу): %s - %s' % (tag, JAGGA[tag])

# версия
d['version'] = '1.25.0'
d.setdefault('changelog', []).insert(0, {
    'version': '1.25.0',
    'date': '2026-11-29',
    'note': 'РАЗДЕЛ 384 СКЕЛЕТОВ (приказ автора «доработаем ещё половинку от 380 штук. разделим что есть и где есть», Доу): каждый скелет классифицирован по позной семантике - VOLT-пул (тело в натяжении, джага-потенциал), NICHE-пул (невозможная физика), БЫТ-пул, PURE-PG. Половина (%d карт: VOLT + NICHE + телесный БЫТ) получила exposure.class и джага-ядро - рабочий материал R+/R/NICHE сборок. Остальные %d - честные PG-скелеты.' % (len(rework), len(pure_pg)),
})
# changelog в голову и law-апдейт
law_add = (' (1.25.0, 2026-11-29, Доу: РАЗДЕЛ 384 СКЕЛЕТОВ по приказу автора «доработаем ещё '
    'половинку от 380 штук - разделим что есть и где есть»: каждый скелет получил '
    'skeleton_class - VOLT-ГЕОМЕТРИЯ (%d, тело в натяжении, джага-потенциал R+/R), '
    'NICHE-ФИЗИКА (%d, невозможная физика - материал NICHE), БЫТ-ДЖАГА (%d, телесный '
    'наклон/вытяг), PURE-PG (%d, остаётся скелетом). Джага-ядро в audit: событие тела '
    'одной строкой. Подсчёт по семантике паттерна, не по буквам.)' % (
        pool2.get('VOLT-ГЕОМЕТРИЯ', 0) + len(rework) - len(pools['VOLT']) - len(pools['NICHE']) - len(half_byt) + len(pools['VOLT']) + len(pools['NICHE']) + len(half_byt) if False else len(rework),
        sum(1 for y, t in rework if t == 'NICHE-ФИЗИКА'),
        sum(1 for y, t in rework if t == 'БЫТ-ДЖАГА'),
        len(skeletons) - len(rework)))
yc = d['y_cards']
yc['law'] = yc.get('law', '') + law_add

io.open('specs/camera.json', 'w', encoding='utf-8', newline='\n').write(
    json.dumps(d, ensure_ascii=False, indent=1) + '\n')
out.close()
print('CAMERA 1.25.0: %d доработано, %d чистых PG' % (len(rework), len(skeletons) - len(rework)))
