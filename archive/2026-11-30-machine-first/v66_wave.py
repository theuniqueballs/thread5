#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""В66 WAVE executor: carriers.json (specs + oracle mirror) → camera.json → dresser.json.

Каждая правка — точная замена с подсчётом попаданий; скрипт падает, если
замена не нашлась или нашлась не там, где ожидалось. Запись — только через
spec_io.dump_spec (канон: ensure_ascii=False, indent=1, trailing newline).
"""
import json
import sys
from pathlib import Path

ROOT = Path("/home/z/t5-work")
sys.path.insert(0, str(ROOT / "tools"))
import spec_io  # noqa: E402

report = []

def replace_exact(owner, field, old, new, expect=1):
    """Точная замена в строке с контролем числа попаданий."""
    n = owner[field].count(old)
    if n != expect:
        raise SystemExit(f"FAIL {owner.get('id','?')}.{field}: ожидано {expect}, найдено {n}: {old[:70]!r}")
    owner[field] = owner[field].replace(old, new)
    report.append(f"{owner.get('id','?')}.{field}: {old[:60]!r} -> {new[:60]!r}")

# ============================================================ WAVE A: carriers
CARRIER_PHRASE = {
    "CR-W33": ("the soaked fabric plastered sheer along the spine line, the back reading through like a map it did not volunteer",
               "the soaked fabric plastered sheer along the spine line, back visible through sheer spine panel, see-through"),
    "CR-A16": ("the undercurve reading where the water meets it",
               "underboob curve at the waterline, wet cloth clinging"),
    "CR-L01": ("the bra's band reading through the tight white tee at the spine",
               "bra band visible through the tight white tee"),
    "CR-B22": ("the bra's cup-edge ridge reading through the blouse",
               "bra cup edge visible through the blouse"),
    "CR-B55": ("the two low ridges reading through the dry dark garment",
               "two rib ridges visible through the dark garment"),
    "CR-B23": ("the strap's line across her back readable through the tight bodice",
               "strap line across the back visible through the bodice"),
    "CR-B35": ("the working forearm readable: tendons for the living part, thin cables for the chrome part",
               "working forearm, tendons standing out, veins raised"),
    "CR-B41": ("both palms pressed flat: the skin tension readable flat between the knuckles",
               "palms pressed flat, skin stretched taut between the knuckles"),
    "CR-B52": ("the hip's curve tilting its own read through the smooth skirt",
               "hip curve tilted against the smooth skirt, fabric pulled taut"),
    "CR-B58": ("the wet suit drawing its own contour map of the body beneath",
               "wet suit clinging to the body beneath, every contour visible"),
    "CR-B65": ("the strain's dark vein-map climbing the side",
               "dark strained veins climbing the side of the waist"),
    "CR-F10": ("the pigeon pose's deep hip opening, the leggings' full map",
               "the pigeon pose's deep hip opening, leggings showing the full crotch seam line"),
    "CR-B04": ("the contour of her apex readable through the thick sweater",
               "nipple bump contour visible through the thick sweater"),
    "CR-B25": ("the apex leading the whole lean into the turn",
               "chest leading the whole lean into the turn"),
    "CR-B27": ("the darkness of the apex under the pale one-piece, dry and defiant",
               "dark nipple shadow under the pale one-piece, dry"),
    "CR-D18": ("the spin's flare lifting the skirt's whole bell at the apex",
               "skirt bell lifted at the top of the swing"),
    "CR-D26": ("the swing's apex and drop at the chain's turn, the skirt's physics honest",
               "the swing's top arc and drop at the chain's turn, the skirt's physics honest"),
    "CR-M02": ("the crossbody bag's strap riding the apex at every step's bounce",
               "the crossbody bag's strap riding the highest point of the bust at each step"),
    "CR-C06": ("the miniskirt's coverage arithmetic lost to the staircase behind her",
               "miniskirt hem failing to cover from the staircase below (upskirt)"),
    "CR-D10": ("the jump-rope's double beat, the sports bra's losing arithmetic",
               "the jump-rope's double beat, sports bra losing the hold, chest straining the band"),
    "CR-M16": ("the measuring tape's overlap at the bust line, the atelier's own arithmetic",
               "the measuring tape's seam overlap at the bust line, pins marking the fit"),
    "CR-U13": ("the hotel robe at the breakfast bar's edge, the belt's loose arithmetic",
               "the hotel robe at the breakfast bar's edge, belt loosely cinched, one notch open"),
    "CR-B28": ("the swimsuit's thin padding defeated by the cold water's verdict",
               "swimsuit padding gone thin, cold water pulling the fabric tight"),
    "CR-E39": ("the collar open down to the sternum, the buttons holding their verdict",
               "the collar open down to the sternum, buttons straining, one button holding shut"),
    "CR-G12": ("the full-length against the atelier's measuring wall, the tape's verdict pending",
               "the full-length against the atelier's measuring wall, tape slack around the waist"),
    "CR-H06": ("the ears' tips burning their verdict at the compliment's landing",
               "ear tips flushed red, ears pinned back"),
    "CR-H10": ("the pupils' widen at her own reflection's argument",
               "pupils wide at her own reflection, eyes locked on the mirror"),
    "CR-D25": ("the trampoline's full amplitude claiming the crop top's whole argument",
               "bounce pulling the crop top up, midriff bared"),
    "CR-E12": ("the blouse's last button doing all the work of the whole argument",
               "the last button holding the shirt shut, fabric pulling"),
    "CR-F13": ("the passenger slouch, knees on the dash, the skirt's last argument",
               "the passenger slouch, knees on the dash, skirt hem stretched over the thighs"),
    "CR-G07": ("the hip-height frame through the door's gap, everything else cropped out of the argument",
               "the hip-height frame through the door's gap, everything else cropped out of frame"),
    "CR-L11": ("the borrowed jacket one size small across the back seam, the shoulders' argument",
               "the borrowed jacket one size small across the back seam, seam pulling across the shoulders"),
    "CR-U01": ("one arm in the sleeve, the other out, the shirt's argument with the clock",
               "one arm in the sleeve, the other out, shirt caught mid-change"),
    "CR-U12": ("the wet suit under the dry wrap at the pool's edge, both losing their arguments",
               "the wet suit under the dry wrap at the pool's edge, both straps slipped off the shoulders"),
    "CR-C01": ("the cheeks claiming the denim's whole back, pocket to pocket",
               "denim pressed pocket to pocket"),
    "CR-D27": ("the herkie's jump, the top's claim and the skirt's flare one event",
               "the herkie's jump, the top pulled up and the skirt flaring in one jump"),
    "CR-E25": ("one sleeve pushed up, the cuff's button gone, the forearm's claim",
               "one sleeve pushed up, cuff button gone, bare forearm out of the sleeve"),
    "CR-F06": ("the squat over the tide pool, the shorts' whole claim",
               "the squat over the tide pool, shorts riding up the thigh"),
    "CR-G01": ("the low angle filling the lower third with the seat's claim",
               "the low angle filling the lower third with the seat edge"),
    "CR-G09": ("the reflection's double in the elevator's brass, front and back one claim",
               "the reflection's double in the elevator's brass, front and back one contact"),
    "CR-L12": ("the shirt open over the swimsuit, the suit's own claim beneath it",
               "the shirt open over the swimsuit, the swimsuit visible beneath"),
    "CR-M06": ("the guitar's waist against hers, the strap's diagonal claim",
               "the guitar's waist against hers, the bag strap crossing diagonally"),
    "CR-M11": ("the big dog's paws landing at her chest's full claim, her laugh one octave up",
               "the big dog's paws landing square on her chest, her laugh one octave up"),
    "CR-M12": ("the backpack's chest strap's double claim at the trail's steepest pitch",
               "backpack chest strap pulling across both sides at the trail's steepest pitch"),
    "CR-S13": ("the goosebumps' field across the bare arms and chest at the locker room's cold",
               "goosebumps across the bare arms and chest at the locker room's cold"),
    "CR-S19": ("the bare back's whole field to the waist's start, the pendant hanging down it",
               "whole bare back open to the waistline, the pendant hanging down it"),
    "CR-I06": ("the bikini's pale borders against the sunned skin, the summer's ledger",
               "the bikini's pale borders against the sun-tanned skin, tan lines showing"),
}
CARRIER_NAME = {
    "CR-B35": ("Forearm Tendon-Cable Map", "Forearm Tendon Raise"),
    "CR-B65": ("Vein-Map Side", "Strained Vein Side"),
    "CR-B60": ("Spore-Map Skin", "Spore-Dotted Skin"),
    "CR-C01": ("Denim Claim", "Denim Press"),
    "CR-S13": ("Goosebumps Field", "Goosebump Spread"),
    "CR-S19": ("Open-Back Field", "Open-Back Expanse"),
}
assert len(CARRIER_PHRASE) == 47 and len(CARRIER_NAME) == 6  # 47 фраз + CR-B60 (только имя) = 48

CARRIER_PATHS = [
    ROOT / "specs" / "carriers.json",
    ROOT / "mini-services" / "ecchi-oracle" / "taxonomy" / "source" / "carriers.json",
]
for path in CARRIER_PATHS:
    car = json.loads(path.read_text(encoding="utf-8"))
    lib = {e["id"]: e for lst in car["classes"].values() for e in lst}
    for cid, (old, new) in CARRIER_PHRASE.items():
        assert lib[cid]["carrier"] == old, f"{path.name}:{cid} фраза не совпала: {lib[cid]['carrier']!r}"
        lib[cid]["carrier"] = new
    for cid, (old, new) in CARRIER_NAME.items():
        assert lib[cid]["name"] == old, f"{path.name}:{cid} имя не совпало: {lib[cid]['name']!r}"
        lib[cid]["name"] = new
    assert car["version"] == "1.0.0"
    total = sum(len(v) for v in car["classes"].values())
    assert total == 462, total
    spec_io.dump_spec(path, car)
    report.append(f"carriers OK: {path.relative_to(ROOT)} (47 фраз + 6 имён, 462, version 1.0.0 сохранён)")

# ============================================================ WAVE B: camera direct cards
CAM = ROOT / "specs" / "camera.json"
cam = json.loads(CAM.read_text(encoding="utf-8"))
cards = {c["id"]: c for c in cam["y_cards"]["cards"]}

# (id, old, new, n_pattern, n_pose, n_juice) — правка одним проходом: pattern + pose + juice
CARD_EDITS = [
    ("Y1", "the under-curve of the chest reading where the cotton's gone transparent with the stretch",
           "chest curve visible under the lifted hem, stretched cotton see-through", 1, 1, 1),
    ("Y81", "laughing down at the hem's argument",
            "laughing down at the hem pressing her knees", 1, 1, 1),
    ("Y86", "apron strings the back's only claim",
            "apron strings crossed over the open back", 1, 1, 1),
    ("Y89", "the whole pose one deep breath from incident",
            "towel held high, nipple slip one tug away", 1, 1, 1),
    ("Y107", "on a swing at the forward apex",
             "on a swing at the top of the arc", 1, 1, 1),
    ("Y150", "watching its own bell in the mirror with the verdict still pending",
             "skirt bell mirrored, hem mid-air", 1, 1, 1),
    ("Y163", "mid-count marking choreography, one arm's arc frozen mid-number, fingers keeping the beat's tally",
             "mid-dance step count, one arm's arc frozen mid-number, fingers counting", 1, 1, 1),
    ("Y176", "on a swing at the back-arc apex, leaned fully back into the push's momentum, chains slack",
             "on a swing leaned fully back, at the top of the back arc, chains slack", 1, 1, 1),
    ("Y186", "throat lengthened, the collection the whole pose",
             "throat exposed, full body visible", 1, 1, 1),
    ("Y189", "harness straps honest about the body's geography",
             "harness straps cutting into the chest, bulge at each strap line", 1, 1, 1),
    ("Y195", "the pose of caught breath",
             "chest rising, breath held", 1, 1, 1),
    ("Y219", "one brow arching the whole sentence, collarbone catching the key",
             "one brow raised high, collarbone catching light", 1, 1, 1),
    ("Y228", "the afternoon's whole argument won",
             "relaxed slump", 1, 1, 1),
    ("Y265", "the chest line reading through the sheer layer",
             "chest visible through the sheer layer, see-through", 1, 1, 1),
    ("Y340", "reading letters embossed into the skin, other hand catching a wandering last letter off the page",
             "tendon lines standing out, hand brushing the forearm", 1, 1, 1),
    ("Y398", "reading a letter as the ink crawls itself across the page toward the ending she already knows",
             "reading a letter, ink still wet on the page", 1, 1, 1),
    ("Y404", "standing at the dream-catalogue wall, pulling one file of somebody else's sleep, reading it like a letter",
             "standing at a filing wall, pulling one paper file, reading it", 1, 1, 1),
    ("Y431", "leaning over the contract while gold writes the seal by itself across the page",
             "leaning over the contract, gold seal stamped on the page", 1, 1, 1),
    ("Y433", "flipping the ledger's pages backward toward zero-owed, debts running in reverse",
             "flipping the ledger's pages backward [INTENTIONAL], pages fanning", 1, 1, 1),
    ("Y436", "the strap winning the shoulder's argument",
             "purse strap digging into the shoulder, shoulder dipped low", 1, 1, 1),
    ("Y442", "braced over the viewer's headboard, both palms on the rails behind the lens, weight forward on the arms, the chest the closest claim after the face",
             "braced over the headboard, chest closest to camera, weight on both palms", 1, 1, 1),
    ("Y458", "the whole weight reading in the bare waist",
             "whole weight settled in the bare waist, midriff compressed", 1, 1, 1),
    ("Y471", "elbows claiming its polished curve, writing while sunrise walks the grain",
             "elbows resting on the coffin lid, writing, morning light on the wood grain", 1, 1, 1),
    # modern-волна: вплетение 1:1 от новой фразы носителя
    ("Y543", "the cheeks claiming the denim's whole back, pocket to pocket",
             "denim pressed pocket to pocket", 1, 0, None),
    ("Y545", "one arm in the sleeve, the other out, the shirt caught mid-change by the clock's argument",
             "one arm in the sleeve, the other out, shirt caught mid-change", 1, 0, None),
    ("Y545", "the boyfriend tee's hemline at mid-thigh, nothing beneath but the morning",
             "boyfriend tee hemline at mid-thigh, no bra", 1, 0, None),
    ("Y546", "the bra's band reading through the tight white tee at the spine",
             "bra band visible through the tight white tee at the spine", 1, 0, None),
    ("Y551", "the miniskirt's coverage arithmetic lost to the staircase behind her",
             "upskirt from below the staircase, hem failing to cover", 1, 0, None),
    ("Y555", "the bust's apex leading the lean",
             "the bust leading the lean, chest low", 1, 1, None),
    ("Y561", "the contour of her apex readable in the backlight",
             "nipple bump visible through the sheer panel in the backlight", 1, 0, None),
    ("Y563", "breath reopening a porthole in the fogged glass",
             "handprint clearing in the fogged glass", 1, 1, None),
    ("Y565", "the hip's curve tilting its own read into the whole line",
             "hip curve tilted", 1, 0, None),
    # fallout CR-G01 (вне списка 31, но фраза носителя вплетена в паттерн)
    ("Y579", "the low angle filling the lower third with the seat's claim",
             "the low angle filling the lower third with the seat edge", 1, 0, None),
]
POSE_EDITS = [
    ("Y543", "denim claim pocket to pocket", "denim pressed pocket to pocket", 1),
    ("Y551", "coverage arithmetic lost", "hem failing to cover", 1),
]

for yid, old, new, np_, ns, nj in CARD_EDITS:
    c = cards[yid]
    replace_exact(c, "pattern", old, new, np_)
    if ns:
        replace_exact(c["components"], "pose", old, new, ns)
    if nj is not None:
        ju = c["combo"]["juice"]
        n = ju.count(old)
        if n != nj:
            raise SystemExit(f"FAIL {yid}.juice: ожидано {nj}, найдено {n}: {old[:60]!r}")
        if n:
            c["combo"]["juice"] = ju.replace(old, new)
            report.append(f"{yid}.combo.juice: {old[:50]!r} -> {new[:50]!r}")
for yid, old, new, n in POSE_EDITS:
    replace_exact(cards[yid]["components"], "pose", old, new, n)

# ---- Wave C: зеркала имён переименованных носителей (combo.carriers + built_from)
NAME_MIRRORS = [
    ("CR-B35 Forearm Tendon-Cable Map", "CR-B35 Forearm Tendon Raise", 3),
    ("CR-B65 Vein-Map Side", "CR-B65 Strained Vein Side", 8),
    ("CR-B60 Spore-Map Skin", "CR-B60 Spore-Dotted Skin", 1),
    ("CR-C01 Denim Claim", "CR-C01 Denim Press", 21),
    ("CR-S19 Open-Back Field", "CR-S19 Open-Back Expanse", 2),
]
def count_strings(obj, needle):
    if isinstance(obj, dict):
        return sum(count_strings(v, needle) for v in obj.values())
    if isinstance(obj, list):
        return sum(count_strings(v, needle) for v in obj)
    if isinstance(obj, str):
        return obj.count(needle)
    return 0

def apply_replace(obj, old, new):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(v, str):
                obj[k] = v.replace(old, new)
            else:
                apply_replace(v, old, new)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            if isinstance(v, str):
                obj[i] = v.replace(old, new)
            else:
                apply_replace(v, old, new)

for old, new, expect in NAME_MIRRORS:
    n = count_strings(cam, old)
    if n != expect:
        raise SystemExit(f"FAIL mirror {old!r}: ожидано {expect}, найдено {n}")
    apply_replace(cam, old, new)
    report.append(f"name mirror: {old!r} -> {new!r} ×{n}")

# ---- версия + changelog + law
assert cam["version"] == "1.28.0"
cam["version"] = "1.29.0"
CHANGE_NOTE = (
    "В66 ВОЛНА «each word draws» (проза-аудит 2026-11-30, закон В66/LAWS §31): корень диалекта выкорчеван в ИСТОЧНИКЕ — "
    "48 носителей specs/carriers.json переведены на данбоoru-токены (apex/arithmetic/verdict/argument/claim/map/field/"
    "reading-through → chest leading the lean / hem failing to cover / buttons straining / seam pulling / visible through / "
    "tan lines showing; имена: Forearm Tendon Raise, Strained Vein Side, Spore-Dotted Skin, Denim Press, Goosebump Spread, "
    "Open-Back Expanse), зеркало mini-services/ecchi-oracle/taxonomy/source/carriers.json синхронно байт-в-байт (version-"
    "equality тест); CR-коды, классы и mech_groups не тронуты (462). 31 карта одним проходом (pattern + components.pose + "
    "combo.juice): Y1 Y81 Y86 Y89 Y107 Y150 Y163 Y176 Y186 Y189 Y195 Y219 Y228 Y265 Y340 Y398 Y404 Y431 Y433 Y436 Y442 Y458 "
    "Y471 Y543 Y545 Y546 Y551 Y555 Y561 Y563 Y565; fallout-вплетение 1:1 перерождено от новых фраз (Y579 seat edge); "
    "«—»-карты без эрот-маркеров (замок test_dirty_audit цел), Y362 гроссбух — настоящий предмет сцены, не тронут; "
    "dresser combo_book CB-RP-21: хвост «the shoulder's argument honest» → «shoulder planted» (dresser 1.11.1)."
)
assert cam["changelog"][0]["version"] == "1.28.0"
cam["changelog"].insert(0, {"version": "1.29.0", "date": "2026-11-30", "note": CHANGE_NOTE})
law = cam["y_cards"]["law"]
assert "1.28.0" in law
cam["y_cards"]["law"] = law + (
    " 1.29.0 (В66 волна «each word draws», закон В66/LAWS §31): носитель-фразы carriers.json — данбоoru-first (48 правок, "
    "зеркало оракула синхронно), 31 карта пересобрана одним проходом (pattern/pose/juice), вплетение 1:1 несёт новую фразу "
    "носителя (Y543/Y545/Y546/Y551/Y555/Y561/Y563/Y565/Y579); CR-коды, классы экспозиции и mech_groups не тронуты."
)
spec_io.dump_spec(CAM, cam)
report.append("camera OK: version 1.29.0, changelog head 1.29.0, law +1.29.0, 31 direct + Y579 + name mirrors")

# ============================================================ dresser.json
DR = ROOT / "specs" / "dresser.json"
dr = json.loads(DR.read_text(encoding="utf-8"))
cb20 = dr["y_stack"]["combo_book"]["groups"]["R_PLUS"]["combos"][20]
assert cb20["id"] == "CB-RP-21", cb20["id"]
OLD_JUICE = "the shirt hem tucked by the raised arm, a fabric bridge across the ribs holding the line, the shoulder's argument honest"
assert cb20["juice"] == OLD_JUICE, cb20["juice"]
cb20["juice"] = ("the shirt hem tucked by the raised arm, a fabric bridge across the ribs holding the line, "
                 "shoulder planted")
assert dr["version"] == "1.11.0"
dr["version"] = "1.11.1"
dr["changelog"].insert(0, {
    "version": "1.11.1",
    "date": "2026-11-30",
    "note": ("В66 точечная правка (проза-аудит 2026-11-30, закон В66/LAWS §31): combo_book R_PLUS CB-RP-21 "
             "(источник Y16) — хвост сока «the shoulder's argument honest» → «shoulder planted» "
             "(абстракция «argument» — не рисуемое слово); 14 вербатим-якорей сока и словарь тегов не тронуты."),
})
spec_io.dump_spec(DR, dr)
report.append("dresser OK: CB-RP-21 juice хвост заменён, version 1.11.1, changelog head")

print("\n".join(report))
print(f"\nTOTAL report lines: {len(report)}")
