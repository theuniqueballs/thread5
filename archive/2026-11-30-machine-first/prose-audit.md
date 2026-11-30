# АУДИТ ПРОЗЫ-ДИАЛЕКТА В66 — DATA-АКТИВЫ (2026-11-30)

**Задача (2-c):** 7 спеков на остатки «приватного литературного диалекта» и не-данбоoru-многословия после В66/Prose PLUS v3 (LAWS §31, gates.json 1.33.0, raw-plus.json 3.0.0).
**Метод:** сканер `/tmp/prose_audit.py` (python3, JSON-обход, словари из gates.json `posFloors.metaphorObjects` (phrases ×5, nouns ×8) + расширение: лит-периоды (reading where / reading through / the under-curve / argument / arithmetic / verdict / caught breath / ink crawls / the whole pose / story / whisper / murmur…), предметные метафоры-расширения (choreography / symphony / geography / architecture), абстракции (grace/mood/aura/apex…), притяжательные цепочки («the X's weight»), многосоюзные паттерны (>25 слов с which/where/while), служебное «claim» вне подписи «— the X is the claim, Y-made» (whitelist: is/are/holds + (the only) claim). Результаты: `/tmp/prose_audit_results.json`.
**Классификация:** `HARD` = В66-нарушение (метафора-объект / лит-период / служебное слово в POS-прозе); `SOFT` = смежные классы (В64 техника-слова, притяжательный диалект, абстракции); `[INTENTIONAL]`/настольный предмет = легален (справка).

---

## 0. СВОДКА

| файл | сканировано | HARD В66 | SOFT (В64/диалект/абстракция) | вердикт |
|---|---|---|---|---|
| camera.json | 583 карт (536 combo) | **60 карт** = 31 direct + 51 через combo.carriers (6 overlap) | 88 карт В64 · 57 диалект-притяжений · 12 многосоюзных | **ВОЛНОВАЯ ПЕРЕСБОРКА** |
| carriers.json | 462 носителя | **48 носителей** | 56 притяжений · 22 абстракции · 13 В64 | **ВОЛНА (корень диалекта)** |
| closet.json | 121 вещь | **3** (CL-DR-12, CL-SK-06, CL-TS-14) | 2 В64-спорных · 1 ложное срабатывание | точечные правки |
| marks.json | 42 метки | **1** (MK-F01) | 2 «story» | точечные правки |
| body.json | 32 формулы NATURAL v2 | **0** (§11 — легальная контакт-геометрия) | 1 не-рисуемая («gravity voting») | точечная правка ×1 |
| salon.json | 72 причёски | **0** | 0 | эталон, не трогать |
| dresser.json | y_stack 920 строк | **1** (combo_book R_PLUS[20].juice) | claim-хиты — только русский закон-текст (метаданные, не POS) | точечная правка ×1 |

**Итого правок (В66-минимум): ~138** (48 носителей + 82 карты camera + 3 closet + 3 marks + 1 dresser + 1 body). С В64-волной по camera (+88) ≈ 226.

**Ответ на вопрос о combo-блоках:** из 536 combo-блоков все несут `combo.carriers` в ID-форме CR-XX-NN (данбоoru-форма ок), но `combo.juice` у legacy-волны Y1–Y512 — копия лит-паттерна (1095 prose-юнитов vs 72 token-like). Прозу диалекта в juice несут **31 карта** (таблица §1.2); ещё **51 карта** тянет диалект через имена/фразы носителей carriers.json (список §1.3) — чинятся автоматически после carriers-волны (swap код не меняет, правится фраза в источнике). Modern-волна Y560–Y583 данбоoru-first (проверено test_volt_arsenal), остатки — Y561/Y563/Y565 (3 хвоста).

---

## 1. specs/camera.json (1.28.0) — Y-колода, 583 карт

### 1.1. Юридическая рамка правок
Карта с метафорой чинится В ИСТОЧНИКЕ (LAWS §31.5, §17): правка = `pattern` + `components.pose` + `combo.juice` одной карты одним проходом (вплетение 1:1 перерождает само). Прецедент Y24: «chest map» → «fabric stretched tight over the breasts» (1.28.0, уже в спеке — формула закреплена в test_metaphor_floor.test_replacement_formula_clean).

### 1.2. HARD-нарушители direct (31 карта) — таблица правок

| id | фрагмент (≤80) | нарушение | замена (данбоoru-first) |
|---|---|---|---|
| Y1 | «the under-curve of the chest reading where the cotton's gone transparent with the stretch» | лит-период ×4 формулы (under-curve/reading where/gone transparent) | «chest curve visible under the lifted hem, stretched cotton see-through» |
| Y81 | «laughing down at the hem's argument» | абстракция-«argument» | «laughing down at the hem pressing her knees» |
| Y86 | «apron strings the back's only claim» | служебное «claim» в POS-прозе | «apron strings crossed over the open back» |
| Y89 | «the whole pose one deep breath from incident» | LAWS-пример лит-периода (§31.3) | «towel held high, nipple slip one tug away» |
| Y107 | «on a swing at the forward apex» | абстракция «apex» | «on a swing at the top of the arc, legs extended» |
| Y150 | «watching its own bell in the mirror with the verdict still pending» | абстракция «verdict» | «dress mid-twirl, skirt bell mirrored, hem mid-air» |
| Y163 | «mid-count marking choreography, fingers keeping the beat's tally» | предмет-метафора choreography + tally | «mid-dance step count, fingers counting, face professional blank» |
| Y176 | «on a swing at the back-arc apex, leaned fully back into the push's moment» | apex + «push's moment» | «on a swing leaned fully back, chains taut, at the top of the back arc» |
| Y186 | «throat lengthened, the collection the whole pose» | лит-период, обрывочная грамматика | «elbows wide, throat exposed, full body visible» |
| Y189 | «harness straps honest about the body's geography» | предмет-метафора geography | «harness straps cutting into the chest, bulge at each strap line» |
| Y195 | «the pose of caught breath» | лит-фрагмент не-рисуемое | «chest rising, breath held, back against the wall» |
| Y219 | «one brow arching the whole sentence, collarbone catching the key» | лит-период («sentence», «key») | «one brow raised high, collarbone catching light» |
| Y228 | «the afternoon's whole argument won» | абстракция «argument» | «eyes half-closed, cheek in palm, relaxed slump» |
| Y265 | «the chest line reading through the sheer layer» | лит-период «reading through» | «chest visible through sheer layer, see-through» |
| Y340 | «reading letters embossed into the skin, catching a wandering last letter off the page» | В17-псевдотекст + сюр («page» без книги) | «forearm raised, tendon lines standing out, hand brushing the forearm» |
| Y398 | «reading a letter as the ink crawls itself… the ending she already knows» | самопишущие чернила (В17) + лит-период | «seated on desk edge, reading a letter, ink still wet on the page» |
| Y404 | «dream-catalogue wall, pulling one file of somebody else's sleep» | сюр-абстракция без [INTENTIONAL] | «standing at a filing wall, pulling one paper file, reading it» (+[INTENTIONAL] при нише) |
| Y431 | «gold writes the seal by itself across the page» | В17 самопишущий предмет | «leaning over the contract, gold seal stamped on the page» |
| Y433 | «flipping the ledger's pages backward toward zero-owed, debts running in reverse» | ledger = настоящий предмет БЕЗ [INTENTIONAL] + сюр «debts running in reverse» | «flipping the ledger's pages backward [INTENTIONAL], pages fanning» |
| Y436 | «the strap winning the shoulder's argument» | абстракция «argument» | «purse strap digging into the shoulder, shoulder dipped low» |
| Y442 | «the chest the closest claim after the face» | служебное «claim» + «behind the lens» (В64) | «braced over the headboard, chest closest to camera, weight on both palms» |
| Y458 | «the whole weight reading in the bare waist» | лит-период «the whole weight reading» | «whole weight settled in the bare waist, midriff compressed» |
| Y471 | «elbows claiming its polished curve, writing while sunrise walks the grain» | claiming + метафора «sunrise walks» | «elbows resting on the coffin lid, writing, morning light on the wood grain» |
| Y543 | «denim claim pocket to pocket» | служебное «claim» (в carrier_matrix назван «контакт-геометрией», но слово-паразит) | «denim pressed pocket to pocket against the glass» |
| Y545 | «the shirt caught mid-change by the clock's argument» + «nothing beneath but the morning» | абстракция «argument» + поэтическое «nothing beneath» (nudeTruth: носителем не считается) | «shirt caught mid-change, one arm in sleeve, boyfriend tee hemline at mid-thigh, no bra» |
| Y546 | «the bra's band reading through the tight white tee at the spine» | лит-период «reading through» (копия CR-L01) | «bra band visible through the tight white tee at the spine» |
| Y551 | «the miniskirt's coverage arithmetic lost to the staircase» | абстракция «arithmetic» (копия CR-C06) | «upskirt from below the staircase, hem failing to cover» (карта R — маркер легален) |
| Y555 | «the bust's apex leading the lean» | абстракция «apex» (грань-X волна — сохранять built_from/corridor!) | «the bust leading the lean, chest low, weight on the toes» |
| Y561 | «the contour of her apex readable in the backlight» | «apex» + «readable» (modern-волна — сохранять pasties/sheer-токены ≥2) | «nipple bump visible through the sheer panel in the backlight» |
| Y563 | «breath reopening a porthole in the fogged glass» | метафора «porthole» + агент-дыхание | «handprint clearing in the fogged glass, towel held by one hand» |
| Y565 | «the hip's curve tilting its own read into the whole line» | лит-период «its own read» (modern — сохранять string bikini/wet body) | «hip curve tilted, bikini strings side-tied, wet body» |

### 1.3. HARD через combo.carriers (51 карта, чинятся carriers-волной)
Карты, чьи combo-блоки ссылаются на носители-диалект из §2 (CR-B25 Apex / CR-B27 Apex / CR-B65 Vein-Map / CR-B35 Tendon-Cable Map / CR-S19 Open-Back Field / CR-S13 Goosebumps Field / CR-C06 Staircase Arithmetic / CR-B58 Contour Map / CR-B04 apex / CR-D10 arithmetic / CR-E12 argument / CR-G12 verdict и др.):
`Y6 Y14 Y23 Y60 Y69 Y83 Y103 Y104 Y116 Y143 Y150 Y176 Y188 Y190 Y195 Y198 Y225 Y243 Y245 Y264 Y283 Y292 Y308 Y332 Y340 Y343 Y378 Y388 Y391 Y395 Y405 Y417 Y418 Y429 Y474 Y477 Y561` (+ смежные из списка 60). Правка = замена фразы в carriers.json; CR-коды НЕ удалять (пин test_carrier_wave:114), mech_groups не менять (пин :178).

### 1.4. SOFT-классы (отдельные волны, гейты уже WARN)
- **В64 техника-слова в паттернах legacy — 88 карт:** `frame` ×101 хит («frame's edge», «top frame edge»), `lens` ×70 («eyes into the lens», «behind the lens»), `camera` ×36, `film` ×4, `framed` ×3, `canvas` ×2, `brush` ×2. Семейство-пример: Y413–Y421 «lips at the top frame edge mid-whisper, eyes into the lens» (9 карт: whisper-абстракция + lens). Гейт posFloors.metaWords поймает при applyFrom 37.
- **Y560 «jacket-framed» (modern-волна):** test_volt_arsenal В64-чек не содержит слова «framed» (только «frame») — тест молчит, а gates-гейт WARN поставит. Добавить «framed» в тест-список при волне.
- **Притяжательный диалект «the X's Y» — 57 карт** (POSS_CHAIN): семейства `X's edge` ×26 (bench's/bed's/counter's/pool's…), `X's line` ×10 (throat's/back's/spine's…), `X's weight` ×9 (hem's/skirt's/spine's/coat's…), прочие (wind's pull, hem's argument, pulse's weight, coin's warmth). Формула замены: «the X's edge» → «the edge of the X» / данбоoru-токен («bed's edge» → «sitting on bed edge» уже близко к токену — менять только в ПОС-несущих паттернах, не в мета-полях). Не канонизировать вслепую: часть пинов держит эти формы (см. §8.9).
- **VERBOSE многосоюзные — 12 карт:** Y1 (36 слов), Y32 (31), Y258 (34), Y343 (33, «while the water jet stands as a bridge arch» — метафора), Y427 (33, piggy-bank «mouth swallows»), Y484 (29), Y497 (32), Y502 (27), Y531 (36), Y547 (34), Y562 (54 — modern!), Y570 (47). Плюс 94 паттерна >30 слов вообще — при волне сжать до 1 семантической строки (закон №24 + В66 §3).

### 1.5. Легальные (не трогать)
- **Y362 «ledger balanced on one thigh»** — настоящий предмет сцены (гроссбух у бедра на столе-парте). Рекомендация: добавить пометку `[INTENTIONAL]` в паттерн (легализация по В66), удалять предмет НЕ надо.
- Y560–Y566, Y564: подписи «— the X is/are/holds the claim, Y-made» — установленный формат, законен (test_metaphor_floor.test_claim_signature_clean).

---

## 2. specs/carriers.json (462 носителя, 14 классов) — корень диалекта

Носитель-фраза вплетается в POS «чистыми словами» (raw-plus law_y_pattern_clean): фраза с метафорой-словом в POS не доезжает. carriers.json кормит Y-карты (Y546 ← CR-L01, Y551 ← CR-C06, Y555 ← CR-B25, Y561 ← CR-B04) и комбо-книгу dresser — поэтому волна начинается здесь.

### 2.1. HARD-носители (48) — таблица правок

| id | фрагмент (≤80) | нарушение | замена (данбоoru-first) |
|---|---|---|---|
| CR-W33 | «the back reading through like a map it did not volunteer» | map + reading through + лит-период | «back visible through sheer spine panel, see-through» |
| CR-A16 | «the undercurve reading where the water meets it» | лит-период ×2 | «underboob curve at the waterline, wet cloth clinging» |
| CR-L01 | «the bra's band reading through the tight white tee at the spine» | reading through | «bra band visible through the tight white tee» |
| CR-B22 | «the bra's cup-edge ridge reading through the blouse» | reading through | «bra cup edge visible through the blouse» |
| CR-B55 | «the two low ridges reading through the dry dark garment» | reading through | «two rib ridges visible through the dark garment» |
| CR-B23 | «the strap's line across her back readable through the tight bodice» | readable | «strap line across the back visible through the bodice» |
| CR-B35 | «the working forearm readable: tendons for the living part, thin cables» (+ name «Forearm Tendon-Cable Map») | readable + machine-метафора + map в имени | «working forearm, tendons standing out, veins raised» (имя: Forearm Tendon Raise) |
| CR-B41 | «both palms pressed flat: the skin tension readable flat between the knuckles» | readable | «palms pressed flat, skin stretched taut between the knuckles» |
| CR-B52 | «the hip's curve tilting its own read through the smooth skirt» | «its own read» | «hip curve tilted against the smooth skirt, fabric pulled taut» |
| CR-B58 | «the wet suit drawing its own contour map of the body beneath» | map-метафора | «wet suit clinging to the body beneath, every contour visible» |
| CR-B65 | «the strain's dark vein-map climbing the side» (+ name «Vein-Map Side») | vein-map | «dark strained veins climbing the side of the waist» (имя: Strained Vein Side) |
| CR-B60 | name «Spore-Map Skin» | map в имени (фраза чиста) | имя: Spore-Dotted Skin |
| CR-F10 | «…the leggings' full map» | map | «leggings showing the full crotch seam line» |
| CR-B04 | «the contour of her apex readable through the thick sweater» | apex + readable | «nipple bump contour visible through the thick sweater» |
| CR-B25 | «the apex leading the whole lean into the turn» | apex | «chest leading the whole lean into the turn» |
| CR-B27 | «the darkness of the apex under the pale one-piece, dry and defiant» | apex-эвфемизм | «dark nipple shadow under the pale one-piece, dry» |
| CR-D18 | «…lifting the skirt's whole bell at the apex» | apex | «skirt bell lifted at the top of the swing» |
| CR-D26 | «the swing's apex and drop at the chain's turn» | apex | «the swing's top arc and drop at the chain's turn» |
| CR-M02 | «the strap riding the apex at every step's bounce» | apex | «strap riding the highest point of the bust at each step» |
| CR-C06 | «the miniskirt's coverage arithmetic lost to the staircase behind her» | arithmetic | «miniskirt hem failing to cover from the staircase below (upskirt)» |
| CR-D10 | «…the sports bra's losing arithmetic» | arithmetic | «sports bra losing the hold, chest straining the band» |
| CR-M16 | «overlap at the bust line, the atelier's own arithmetic» | arithmetic | «seam overlap at the bust line, pins marking the fit» |
| CR-U13 | «the belt's loose arithmetic» | arithmetic | «belt loosely cinched, one notch open» |
| CR-B28 | «swimsuit's thin padding defeated by the cold water's verdict» | verdict | «swimsuit padding gone thin, cold water pulling the fabric tight» |
| CR-E39 | «the buttons holding their verdict» | verdict | «buttons straining, one button holding shut» |
| CR-G12 | «against the atelier's measuring wall, the tape's verdict pending» | verdict | «at the measuring wall, tape slack around the waist» |
| CR-H06 | «the ears' tips burning their verdict at the compliment's landing» | verdict + абстракция «compliment's landing» | «ear tips flushed red, ears pinned back» |
| CR-H10 | «the pupils' widen at her own reflection's argument» | argument + грамматика | «pupils wide at her own reflection, eyes locked on the mirror» |
| CR-D25 | «…amplitude claiming the crop top's whole argument» | claim + argument | «bounce pulling the crop top up, midriff bared» |
| CR-E12 | «…the last button doing all the work of the whole argument» | argument | «the last button holding the shirt shut, fabric pulling» |
| CR-F13 | «knees on the dash, the skirt's last argument» | argument | «knees on the dash, skirt hem stretched over the thighs» |
| CR-G07 | «everything else cropped out of the argument» | argument | «everything else cropped out of frame» |
| CR-L11 | «…the shoulders' argument» | argument | «seam pulling across the shoulders» |
| CR-U01 | «one arm in the sleeve, the other out, the shirt's argument with the clock» | argument | «one arm in the sleeve, the other out, shirt caught mid-change» |
| CR-U12 | «strap at the pool's edge, both losing their arguments» | argument | «both straps slipped off the shoulders at the pool's edge» |
| CR-C01 | name «Denim Claim» / «denim claim» | claim-системное | имя: Denim Press; фраза: «denim pressed pocket to pocket» |
| CR-D27 | «the top's claim and the skirt's flare one event» | claim | «the top pulled up and the skirt flaring in one jump» |
| CR-E25 | «the cuff's button gone, the forearm's claim» | claim | «cuff button gone, bare forearm out of the sleeve» |
| CR-F06 | «squat over the tide pool, the shorts' whole claim» | claim | «squat over the tide pool, shorts riding up the thigh» |
| CR-G01 | «low angle filling the lower third with the seat's claim» | claim | «low angle filling the lower third with the seat edge» |
| CR-G09 | «…front and back one claim» | claim | «pressed to the elevator's brass, front and back one contact» |
| CR-L12 | «shirt open over the swimsuit, the suit's own claim beneath» | claim | «shirt open over the swimsuit, the swimsuit visible beneath» |
| CR-M06 | «waist against hers, the strap's diagonal claim» | claim | «waist against hers, the bag strap crossing diagonally» |
| CR-M11 | «big dog's paws landing at her chest's full claim» | claim | «big dog's paws landing square on her chest» |
| CR-M12 | «the backpack's chest strap's double claim» | claim | «backpack chest strap pulling across both sides» |
| CR-S13 | «the goosebumps' field across the bare arms and chest» (+ name «Goosebumps Field») | field о теле | «goosebumps across the bare arms and chest» (имя: Goosebump Spread) |
| CR-S19 | «the bare back's whole field to the waist's start» (+ name «Open-Back Field») | field о теле | «whole bare back open to the waistline» (имя: Open-Back Expanse) |
| CR-I06 | «fingers against the sunned skin, the summer's ledger» | ledger о теле | «fingers against the sun-tanned skin, tan lines showing» |

### 2.2. SOFT в carriers.json
- Притяжательный диалект ×56 («the sideboob's curve past the armhole's edge» CR-B06, «the cleavage's line» CR-B07…) — вторая очередь: формы содержат данбоoru-ядро, но являются «приватным синтаксисом»; при волне перевести на «X of the Y»/токен.
- Абстракции ×22 (story CR-E31 «one thread from the whole story» → «one loose thread from the seam», whisper/murmur нет).
- В64 ×13: CR-G05 «water-level lens», CR-G08 «the frame's whole election», CR-G13 «the camera following her down the shaft's beam» (камера-субъект; канон-носитель «camera between her knees» легален — Закон 2), CR-S15 «the thigh's soft frame», CR-W34 «crate-canvas dust» (canvas = реальный материал брезента — ложняк, whitelist).
- Пин-риск: test_carrier_wave::test_carriers_source_synced_with_oracle — правка текста носителя не ломает (счёт 462 и version равны оракулу); при version-bump синхронно править `mini-services/ecchi-oracle/taxonomy/source/carriers.json`.

---

## 3. specs/closet.json (121 вещь, 13 полок)

pos-строки данбоoru-first у 118/121; состояние ткани через GAR-F (pools.json gar_f) — легально (gar_f_note: «носители состояний ПОВЕРХ ткани»). Нарушители:

| id | фрагмент | нарушение | замена |
|---|---|---|---|
| CL-DR-12 | «open back field of skin, sequins a coin-shower of light» | field о теле + метафора света «coin-shower» | «open back, bare back skin, sequins sparkling» |
| CL-SK-06 | «stride limited to the slit's verdict» | абстракция «verdict» | «stride limited by the back slit, hem mid-calf» |
| CL-TS-14 | «wrapped as a top, spiral of shadows, body reading through» | reading through | «wrapped as a top, body visible through the wrap, see-through» |
| CL-TS-02 (soft/В64) | «a film of light over the torso» | «film» — метафора света (В64-класс) | «a glossy sheen over the torso» |
| CL-SW-03 (soft/В64) | «matte light-eater, throat framed» | «framed» В64 + «light-eater» метафора | «matte black fabric swallowing light, throat bare above the collar» |
| CL-AC-08 (FP) | «thin-framed glasses, lenses flashing small light-cuts» | ложное срабатывание: очки = настоящий предмет | не трогать (whitelist real prop) |

---

## 4. specs/marks.json (42 метки)

| id | фрагмент | нарушение | замена |
|---|---|---|---|
| MK-F01 | «a freckle field across the shoulders and the bridge of the nose» | field о теле | «freckles across the shoulders and nose bridge» |
| MK-N03 (soft) | «an old scald scar… a kitchen story she retells with relish» | «story» + не-рисуемая наррация | «old scald scar along the hand's edge, shiny healed skin» |
| MK-S07 (soft) | «a tiny scar on one knuckle, story classified» | «story» | «tiny scar on one knuckle» |

---

## 5. specs/body.json (NATURAL v2) — §11 ЛЕГАЛЬНО

Тело-мягкость контакт-геометрией — законная проза (LAWS §11: «the weight settles/pools/spills», «pressed flat where it meets»). geometry_verbs (7) и detail_default_volt (25 состояний) — чистые, НЕ метафоры-объекты. Единственное не-рисуемое:

| id | фрагмент | нарушение | замена |
|---|---|---|---|
| natural_v2.geometry_verbs[2] | «gravity voting one direction» | «voting» — не-рисуемая абстракция | «sagging to one side, uneven pull» |

---

## 6. specs/salon.json (72 HS-причёски) — 0 НАРУШЕНИЙ

pos-строки — чистые данбоoru-токены («blunt chin-length bob», «hime cut with blunt sidelocks», «choppy wolf cut»…). Эталон danbooru-first для остальных спеков. Не трогать.

## 7. specs/dresser.json (y_stack, 920 строк)

- **1 HARD:** `y_stack.combo_book.groups.R_PLUS.combos[20].juice` (источник Y16): «the shirt hem tucked by the raised arm, a fabric bridge across the ribs holding the line, **the shoulder's argument honest**» → заменить хвост на «shoulder pressed honest against the doorframe» (или «fabric bridge across the ribs, shoulder planted»).
- CLAIM_NOUN-хиты (carrier_first.law, carrier_matrix «denim claim легален», combo_book.law «claim-строка») — русский закон-текст метаданных, НЕ POS-проза: не нарушители.
- `y_stack.matrix[*].signal` — данбоoru-токены (handbra / taped nipples / visible pantyline / cameltoe / tight clothes) — чисто. combo_book juice-якоря (33 позиции) — вербатим-чистые, кроме [20]. Пин test_combo_book запрещает трогать 14 вербатим-фрагментов (см. §8.9) — [20] в пинах нет, менять можно.

---

## 8. РИСКИ: ТЕСТ-ПИНЫ (grep tests/python/) — правки не должны ломать

1. **Версия camera.json == «1.28.0»** — пин ×5: test_era_split.py:67, test_carrier_wave.py:72, test_volt_arsenal.py:72, test_old_y_combo.py:50, test_dirty_audit.py::test_versions. Волновой bump → синхронный пин-апдейт всех пяти.
2. **camera.changelog[0] содержит «1.28.0»** — ×3: test_era_split.py:71, test_volt_arsenal.py:74, test_old_y_combo.py:55. Новая запись changelog сверху → добавить «1.28.0»-строку в новый top-элемент или апдейтить тесты.
3. **camera.y_cards.law содержит «1.28.0»** — ×2: test_volt_arsenal.py:73, test_old_y_combo.py:52.
4. **Строки-пины В66-формулы** (test_metaphor_floor.py): словарь phrases («chest map», «elbow's map», «map's every letter», «no claim carried», «no claim riding») и nouns (map/atlas/ledger/poem/verse/hymn/psalm/field) менять нельзя; формулы-замены «fabric stretched tight over the breasts» / «tight fabric on chest» и подпись «— the caught knit is the claim, walk-made» закреплены как CLEAN — новые замены в том же стиле.
5. **camera version «521 карт»** — комментарий test_gates.py:119 (load_y_cards живой camera.json) — комментарий обновить при волне (карт 583).
6. **dresser.json version == «1.11.0»** — ×3: test_carrier_wave.py:73, test_cycle4.py:309, test_rating_laws_author.py:117.
7. **carriers.json = синк оракула**: version == version + сумма классов == 462 (test_carrier_wave.py::test_carriers_source_synced_with_oracle, зеркало mini-services/ecchi-oracle/taxonomy/source/carriers.json). CR-коды не удалять (test_carrier_wave.py:114), mech_groups карт = mech_groups носителя (:178), полки combo.closet существуют в closet.json (:196).
8. **combo-книга juice-вербатимы** (test_combo_book.py::test_key_juice_lines_from_dataset) — 14 фрагментов НЕ трогать, в т.ч. possessive-формы: «the bunched hem pressed flat over her chest by both folded arms», «belt cinch stalled mid-pull against the stool's lean», «the skirt hem pulled taut across her thighs by the straddle», «fabric bridges taut across the ribs» и др. (полный список в тесте). «stool's lean» — притяжение легализовано пином.
9. **span-комбо пин** (test_carrier_wave.py:147-156): Y547 F×B, **Y551 G×C**, Y552 H×E, Y554 W×D — правка паттерна Y551 сохранять mech_groups {G,C} и combo.carriers.
10. **грань-X волна Y555–Y559** (test_old_y_combo.py:140-179): corridor A/B + built_from CARRIER_LIBRARY — Y555 (apex) править с сохранением полей.
11. **Y1–Y512 combo-блок обязателен** (test_old_y_combo.py:12) + «все 559+ карт несут era; legacy ⇔ Y1–Y512; modern ⇔ Y513+» (test_era_split.py:14) — правки не удаляют combo/era ни у одной карты.
12. **modern-волна Y560–Y583** (test_volt_arsenal.py): era=modern, corridor A/B, LAB в trust, built_from CARRIER_LIBRARY ≥2 CR; **≥2 литеральных данбоoru-носителя в паттерне каждой соло-карты / 2girls+≥1 у юри** — замены Y561/Y563/Y565 не должны удалить pasties/sheer/towel/string bikini/see-through/wet body; juice ≤200 знаков; tags ≤6 из словаря-48; CAM-кластер из валидного набора; полки держат класс карты; В64-чек по ЛОКАЛЬНОМУ списку (без «framed» — потому «jacket-framed» Y560 тестом не ловится: добавить «framed» в тест-список при волне).
13. **test_dirty_audit.py**: 14 живых reclassified, GRAN ровно 6, word-boundary-запрет эрот-маркеров (underboob/sideboob/bra/see-through/upskirt/wet…) в паттернах+carriers карт класса «—» — **замены для «—»-карт НЕ должны вводить эрот-токены** (например «upskirt from below» — только для R-этажа Y551; Y86/Y433/Y436/Y442/Y471/Y195/Y219/Y228 — «—», им нейтральные замены).
14. **test_ytrust.py:117-120** — id y-trust ⊆ camera ids; **test_spec_io.py:87** — повторная сериализация camera.json байт-в-байт (править тем же dump-форматом, канон не дрейфует).

**«one deep breath from incident» найден в спеках: да — Y89 (pattern + components.pose)** — LAWS-пример подтвердился, правка в §1.2.

---

## 9. ПОРЯДОК ВОЛН (рекомендация)

1. **Волна A — carriers.json (48 фраз)** → синк оракула; таблица §2.1. Правки текста, версии держать синхронно.
2. **Волна B — camera.json direct (31 карта)**: одна карта = pattern + components.pose + combo.juice одним проходом (§1.2); для «—»-карт нейтральные замены (риск №13); Y362 + [INTENTIONAL]; после волны bump 1.29.0 + пины №1-3.
3. **Волна C — camera combo.carriers swap** (51 карта) — автоматический после волны A (коды те же).
4. **Точечные:** closet ×3 (+2 В64-спорных), marks ×3, dresser ×1 (combo_book [20]), body ×1.
5. **Опционально волна D — В64-чистка camera (88 карт frame/lens/camera)** + «framed» в test_volt_arsenal список.
6. Прогон: tools/validate.py → батарея tests/python (479) → bun-тесты; stamp_era.py --check.

**Сканер сохранён: /tmp/prose_audit.py, результаты: /tmp/prose_audit_results.json** (машиночитаемо, per-row: file/item/field/category/fragment/hit/replacement).
