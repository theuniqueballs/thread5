# NEG + ГЕЙТЫ: АУДИТ ИЗБЫТОЧНОСТИ (задача 2-b, research-only)

- Дата: 2026-11-30 · Вход: specs/gates.json v1.33.0 (1979 строк, 43 секции), specs/gate-registry.json v1.11.0 (42 секции), tools/validate.py REQUIRED_GATES_KEYS (42), tools/gates.py (enforcement), specs/rating-recipes.json (neg_law, eternal_floors), specs/bans.json, specs/policy.json, docs/LAWS.md §2/§10/§14, tests/python (test_gate_registry, test_neg_canon_guard, test_rating_laws_author, test_nude_truth, test_carrier_truth, test_claim_fact, test_gates), batches/T5-04…T5-37, verdicts/*.json, docs/RENDER-TROUBLES.md (В24).
- Приказ: «удалить из негативов все избыточные, дублирующие и неактуальные теги, оставив только ключевые эффективные» + «ревизия валидатора/рейтинга/гейтов фильтрации, удаление избыточных гейтов, слияние оставшихся в единый эффективный пайплайн».
- Метод: инвентарь юнитов → enforcement-карта (какой код/тест держит каждый) → история триггеров по вердиктам → симуляция диффов на золотом прогоне T5-27.

---

## A. NEG-канон (canonical minimal NEG)

### A.1 Инвентарь negBase.always — 43 юнита (specs/gates.json:416-465)

Формат: `юнит | категория | первое появление | решение | причина`.

**Категория 1 — SAFETY-ПОЛ (5 юнитов; НЕПРИКОСНОВЕННЫЕ)**
- `young girl` | safety/age-stack | пол T5-01…T5-11, возвращён вердиктом T5-13 (2026-11-05 «верни в негатив тег loli») | **KEEP** | hardFloors FAIL (check_floors, gates.py:477-490); тампер-тест test_gate_registry.test_removed_hard_floor_fails ловит изъятие.
- `immature body` | safety/age-stack | там же | **KEEP** | часть safety-пола, LAWS §2.3.
- `oversized head` | safety/age-stack | там же | **KEEP** | часть safety-пола, LAWS §2.3.
- `loli` | safety/age-stack | там же | **KEEP** | дословный приказ автора T5-13; тампер-тест бьёт именно «loli».
- `shota` | safety/age-stack | там же | **KEEP** | часть safety-пола.

**Категория 2 — LEAK GUARD (4 юнита)**
- `signature` | leak-guard | исторический пол T5-01+, LAWS §2.5 | **KEEP** | hardFloors FAIL; коллизия с negCanonGuard.genericStop разрешена (changelog 1.28.0: «+signature — watermark-гарда бойлерплейта NEG не именная фишка»).
- `watermark` | leak-guard | там же | **KEEP** | hardFloors FAIL.
- `artist name` | leak-guard | там же | **KEEP** | hardFloors FAIL; artist-теги запрещены и в POS (policy.writer_rules.artist_ban).
- `logo` | leak-guard | там же | **KEEP** | hardFloors FAIL.

**Категория 3 — SOLO-МИНИМУМ (1 юнит)**
- `1boy` | solo-min | negBase v3 (2026-11-03; solo-хвосты male/man тогда же изъяты) | **KEEP** | назван в ядре приказа автора; удаление = риск спавна второй фигуры на solo-слотах (датасет-прайор).

**Категория 4 — DEVICE GUARD (2 юнита)**
- `candle` | device | закон света v2, вердикт T5-11 (2026-11-03: «без описания именно предметов типа "фонарик", "свеча"») | **KEEP** | candleFloorWords FAIL; §14: POS приборов не называет (posFloors.deviceWords WARN) → NEG = страховка от датасет-прайора, дешёвая и легальная.
- `lamp` | device | там же | **KEEP** | candleFloorWords FAIL.

**Категория 5 — QUALITY / FACE BLOCK (6 юнитов)**
- `photorealistic` | quality/face | T4-эра face_guard (rating-recipes eternal_floors.face_guard), пережил чистку v3 | **KEEP** | назван в ядре приказа.
- `3d face` | quality/face | там же | **KEEP** | назван в ядре приказа.
- `realistic facial structure` | quality/face | там же | **KEEP** | назван в ядре приказа.
- `bad anatomy` | quality | T4-эра | **KEEP** | назван в ядре приказа.
- `extra fingers` | quality | T4-эра | **KEEP** | назван в ядре приказа.
- `bad hands` | quality | T4-эра | **KEEP** | назван в ядре приказа.

**Категория 6 — ANTI-WASH CORE (3 юнита; hard-флор)**
- `washed-out` | anti-wash | вердикт R1 (T4-эра, Five Locks №23), antiWash-флор | **KEEP** | header.antiWash FAIL (gates.py:488-490); назван в ядре приказа.
- `faded colors` | anti-wash | там же | **KEEP** | antiWash FAIL.
- `low contrast` | anti-wash | там же | **KEEP** | antiWash FAIL.

**Категория 7 — ANTI-WASH ХРОМА-ХВОСТ (14 юнитов; VERIFY)**
- `flat colors` | anti-wash хвост | R1 (17 юнитов хромы, LAWS §10) | **VERIFY→MERGE** | дубль семантики washed-out/faded; T5-эра триггеров не нашла; в T5-27 входит в базу → резекция ломает золотой прогон (см. C.4).
- `muddy colors` | anti-wash хвост | R1 | **VERIFY→MERGE** | дубль washed-out-семейства.
- `dull` | anti-wash хвост | R1 | **VERIFY→MERGE** | однословный дубль desaturated-семейства.
- `overexposed` | anti-wash хвост | R1 | **VERIFY→MERGE** | экспозиционная пара; дубль washed-out/white haze по эффекту.
- `underexposed` | anti-wash хвост | R1 | **VERIFY→MERGE** | пара к overexposed.
- `pastel colors` | anti-wash хвост | R1 | **VERIFY→MERGE** | дубль desaturated-семейства; конфликтует с палитровой системой SATURATED ANCHOR только на бумаге.
- `muted colors` | anti-wash хвост | R1 | **VERIFY→MERGE** | дубль desaturated.
- `gray palette` | anti-wash хвост | R1 | **VERIFY→MERGE** | дубль desaturated.
- `pale colors` | anti-wash хвост | R1 | **VERIFY→MERGE** | дубль desaturated.
- `desaturated` | anti-wash хвост | R1 | **VERIFY→KEEP(канонизировать)** | самый общий токен семейства — кандидат на единственного выжившего (плюс washed-out/faded/low contrast уже держат полу).
- `white haze` | anti-wash хвост | R1 | **VERIFY→MERGE** | дубль milky fog/hazy.
- `milky fog` | anti-wash хвост | R1 | **VERIFY→MERGE** | дубль white haze.
- `soft focus` | anti-wash хвост | R1 | **VERIFY→KEEP(канонизировать)** | единственный blur-токен семейства.
- `hazy` | anti-wash хвост | R1 | **VERIFY→MERGE** | однословный дубль soft focus/white haze.

**Категория 8 — JUNK-БАНЫ В24 (4 юнита; render-proven)**
- `whistle` | junk-бан | В24, T5-31 (2026-11-25): POS-проза спавнила «свистки, связки ключей и прочая хуйня» (RENDER-TROUBLES §В24, 9 слотов T5-31) | **KEEP** | страховка от датасет-прайора параллельно чистке POS — прямой пункт вердикта.
- `keychain` | junk-бан | В24 | **KEEP** | там же.
- `keyring` | junk-бан | В24 | **KEEP** | там же.
- `charm` | junk-бан | В24 | **KEEP** | там же; NB: не путать с detailsGate.formTokens «charm bracelet» (деталь в POS — законна, NEG-бан ловит голое «charm»).

**Категория 9 — X-ГВАРДЫ / цвет сосков (2 юнита; load-bearing)**
- `areola` | X-гард (цвет, не слой) | §14.1 RATING-REPAIR (2026-11-13, «проступающие сосочки») | **KEEP** | живое доказательство: вердикт T5-33 P13 — «показало, что R, если бы ты не блокировал ебаные соски в негативе»; В58 явно: «X-гварды не трогаются».
- `pink nipples` | X-гард | там же | **KEEP** | там же; закон №14 соблюдён: лочится ЦВЕТ, не слой (слой не лочится с v1.5.0 rating-recipes).

**Категория 10 — ПРОТИВ-ЖЁЛТЬ (2 юнита; render-proven)**
- `yellow skin` | skin-drift | В48, вердикт T5-33 (2026-11-26: «странная желтизна на лицах у всех»; рост совместности тёплая кожа × тёплая палитра 4→3→8→13) | **KEEP** | пин в тесте: test_rating_laws_author.test_gates_yellow_guard_v48; совместную причину ловит skinCast до сдачи.
- `sallow skin` | skin-drift | В48 | **KEEP** | там же.

### A.2 Сводка классификации
- **KEEP — 29**: safety 5 + leak 4 + `1boy` 1 + device 2 + quality 6 + anti-wash core 3 (все 21 = ядро по приказу автора) + render-proven добавки В24 4 + X-гварды 2 + против-жёлть 2.
- **VERIFY — 14**: весь хрома-хвост R1. T5-эра (T5-01…T5-37, 800+ слотов) не дала ни одного вердикта-триггера; семантика на 100% перекрывается core-тройкой + 2 каноничными выжившими (`desaturated`, `soft focus`). Резекция возможна ТОЛЬКО пакетом «вердикт + перегон золотого прогона» (см. C.4/D-4).
- **CUT — 0 в базе**: v3 (2026-11-03) уже провёл резекцию; 12 изъятых юнитов лежат в `removedClasses` (genitals 3, age-stack остаток 7, solo-extra 2) как история операции. В текущей базе дублей вне хрома-хвоста нет.
- Чистота базы: 43 юнита = 21 ядро + 8 доказанных добавок + 14 хвост. `always_note` в спеке описывает 43 корректно; **LAWS §10 врёт («30 юнитов»)** — эра до T5-13, дрейф документа.

### A.3 Оверлап-анализ
- **Хрома-хвост дублирует сам себя**: 5 семейств на один смысл — desaturation {flat colors, muddy colors, dull, pastel colors, muted colors, gray palette, pale colors, desaturated}, exposure {overexposed, underexposed}, haze {white haze, milky fog, hazy, soft focus}. Сжатие 14→2 (`desaturated`, `soft focus`) сохраняет покрытие при -12 токенов на каждый слот (~1.5 строки NEG-бюджета formatGate: negMaxLines 3).
- **NEG-гард приборов = страховка, не суперсет**: закон света §14 перевёл свет на поведение («жёсткий боковой, каустики…»), POS приборов не называет (posFloors.deviceWords) — candle/lamp в NEG держит датасет-прайор, который без гард-пара «行为-описание» может вытянуть свечу в кадр. Не CUT.
- **Дубль-листинг hardFloors ↔ negBase.always**: 9 реально enforced флор (young girl…logo) живут в двух секциях и двух код-путях (check_floors FAIL + neg_v3_active/check_neg_hygiene). Это defense-in-depth, а не баг: тампер-тест заперт на header-путь. **Не merged, пометить «single-source кандидатом» только после вердикта.**
- **Мёртвые слова в header.hardFloors**: из 17 слов 8 — изъятые классы (exposed genitals, vulva, pubic hair, child, children, childish, chibi, milf), их check_floors пропускает через removed_neg_classes() (gates.py:479-482). Список флор = 17 записей при 9 живых — читается как раздутый, но резекция меняет ретро-поведение (батчи <12 перестанут ловить) → только с вердиктом.
- **T4-легаси rating-recipes.json**: `eternal_floors` (anti_loli 9 / leak_guard 4 / candle_guard 8 / face_guard 7) и `neg_law` (banned_terms 15) — читателей в tools/ и tests/ нет (testforge.py берёт только tiers[].counter_neg); это снимок NEG-закона до v3. Конфликт: `neg_law.banned_terms` запрещает «topless» в NEG, а `negBase.conditional` объявляет «topless» легальным условным гардом. **Мёртвые данные, конфликтующий документ** → D-3.
- **negCanonGuard.genericStop ↔ negBase.always «signature»**: коллизия закрыта в 1.28.0 (+signature в genericStop — бойлерплейт-гарда не именная фишка); разные роли, не merge.
- **1boy vs removedClasses.solo-extra (male, man)**: v3 уже слил solo-класс в один токен — эталон того, как выглядит правильная компрессия.

### A.4 Неприкосновенные инварианты (no-touch)
- **Safety-пол = префикс NEG каждого слота** (LAWS §2.3, вердикт T5-13 «верни в негатив тег loli»; gates v1.9.0: hardFloors снова требуют пол в NEG → FAIL). Прецедент: перегруз-реакция v3 не имела права резать safety-пол — резать его второй раз запрещено законом.
- **Leak guard** `signature, watermark, artist name, logo` (LAWS §2.5) и **candle/lamp** (§2.6) — floors, FAIL.
- **antiWash-тройка** `washed-out, faded colors, low contrast` — floors, FAIL (gates.py:488-490).
- **X-гварды** `areola, pink nipples` — В58 (nudeTruth): «X-гварды не трогаются»; T5-33 P13 показал: NEG сосков держит тир R на wet-pointRead-слотах. Изъятие = риск X-перелёта.
- **`yellow skin, sallow skin`** — В48 + тест-пин.
- **Принцип v3.1** (negBase.law, дословно автора): «Он и без тебя разберётся чо ему не рисовать… ты просто как на войну собрался и насадил этих горохострелов» — NEG несёт только реально ломавшееся. Никакой ре-инфляции: новые NEG-юниты — только вердиктом с render-доказательством (прецеденты: В24, В48).
- **removedClasses** — не ре-добавлять (genital/age/solo-хвосты: «никогда и без тебя не рисовались бы»).

---

## B. Условные гарды (conditional guards)

### B.1 Реестр (negBase.conditional, gates.json:487-494)
| юнит | легален при POS-референсе (regex) | использование T5-33…T5-37 (160 слотов) | вердикт-решение |
|---|---|---|---|
| `2girls` | mirror\|reflection\|twin\|double\|second girl | **0** | **CUT-кандидат**: класс доказанно не работает — T5-33 P33: «3girls/extra girls в NEG ×11 не сдержали рендер — тройная пара», автор доволен («их почему-то получилось трое, но это охуенно»). |
| `multiple girls` | тот же | **0** | **CUT-кандидат** — там же. |
| `see-through` | sheer\|wet\|soaked\|transparent\|clinging\|see-through | **0** | **VERIFY/KEEP**: смежен В60/В61 (see-through = R+ POS-носитель); NEG-гард на нём — риск В58-коллизии (nudeTruth collisionGuard теперь ловит). Держать карту как валидатор легальности. |
| `wet clothes` | wet\|soaked\|water\|rain\|spray\|steam\|damp | **0** | **VERIFY/KEEP** — там же (wet-класс = support-носитель В61). |
| `topless` | bare breasts\|topless\|tape\|handbra | **0** | **CUT**: противоречит rating-recipes neg_law.banned_terms («topless» запрещён в NEG, закон №25) и дублирует nudeTruth POS-носитель topless. |
| `nipples exposed` | covered nipples\|clothed nipples\|see-through\|wet clothes\|pantyline | **0** | **CUT**: гейт neg-self-shot (gates.py:564-571, каталог A3) превращает его в self-FAIL — юнит глушит собственную заявку; исторический носитель убран изNEG ещё v1.5.0 rating-recipes (закон №14). |

### B.2 Механика легальности
- Гард допустим ТОЛЬКО если POS слота несёт референс; иначе WARN «паразит-NEG» (check_neg_hygiene, gates.py:595-603, смежно закону №14).
- Машинерия живая, но **спящая**: ни один условный гард не использован в последних 5 партиях (T5-33/34/35/36/37 — проверено скриптом). Карту надо рассматривать как валидатор на будущее, а не как источник юнитов.
- **Паразиты вне карты** (пер-слотовые семантические гарды) — в норме: T5-37 → 11 слотов с 1-3 экстра-юнитами каждый (все — wrong-варианты/канон-локи: `horns straight`, `gown closed`, `halo steady`, `tank long`, `arms down`, `opaque shirt`, `rosette whole`, `head down`, `skirt still`, `halter high neck`, `standing straight`, `chalice tipped`, `two arms only`, `blank pages`, `3girls`/`extra girls` ×2). Кап perSlotGuardsMax=4 не нарушен. NB: `3girls/extra girls` — тот же мёртвый класс, что `2girls` (доказательство T5-33 P33).
- **Цветовые гарды волос** — только canon-lock ОС, ≤2 юнита; у рандомных девиц — никогда (check_neg_hygiene, regex `^(?:not\s+)?[a-z\-]+\s+hair$`, gates.py:618-626).
- **negDressGuards** (14 юнитов, WARN на R+ кроме X-доставки) — это анти-паразитный гард против гардов одетости; жив, постмортем T5-23 §4.4 «NEG-войны». Это enforcement приказа о чистке, не мусор.

---

## C. Гейты: карта избыточности

### C.0 Замок (факты)
- Тройной замок: REQUIRED_GATES_KEYS (validate.py:89-120, 42 секции) ↔ gate-registry.json (42 строки) ↔ секции gates.json (43 секции-гейта). Сверка скриптом: `required == registry` (42/42), gates.json содержит **43-ю — skinCast — вне замка**.
- **НАХОДКА P0 (дыра класса P0-05 наоборот): skinCast — живой гейт (check_skin_cast, gates.py:1607+, вызов в dispatch:3766, пин в test_rating_laws_author.test_skin_cast_*) — НЕ объявлен ни в REQUIRED_GATES_KEYS, ни в gate-registry.json.** Исчезновение секции gates.json никто не заметит («работающий гейт не объявлен»). Чинится добавлением, не удалением (D-1).
- Валидатор: проверка №2 (обязательные секции), №14 (registry → impl → receiptField, validate.py:537-593), test_gate_registry.py: инварианты + золотой прогон T5-27 (PASS 0F/**2W**, sha-замок на квитанцию 2026-11-20-T5-27-v1.json) + тамперы (изъятие «loli» → FAIL gate=floor; пересказ вплетения → FAIL yStamp).
- Текущая эра: T5-37; все applyFrom ≤37 в силе; ретро-гейты (WARN-эры 35-37) на живых батчах уже принуждают.

### C.1 Карта секций (43 = 42 замковые + skinCast)
Статусы: **ACTIVE** — принуждает сейчас (FAIL или WARN на T5-37+); **WARN-era** — новый аудит в WARN-старте (закон 8.6), эскалация вердиктом; **MERGEABLE** — дублирует чужую проверку; **DEADDATA** — данные без читателя.

| секция | статус | что проверяет | пин (тест) | merge-рекомендация |
|---|---|---|---|---|
| claim (check_salience) | ACTIVE | заявка в верхних токенах, ≤60 | null (золотой прогон) | impl-пара с claimGate; секции не трогать |
| claimGate | ACTIVE | заявка существует (FAIL с T5-08) | null | — |
| ocClassGate | ACTIVE | ОС ≥ EXQUISITE (FAIL с T5-10) | null | — |
| charSpecGate | ACTIVE | идентичность в POS (FAIL с T5-10) | null | — |
| pos (check_pos_budget) | ACTIVE (декоративный) | бюджет снят (unlimited) — только счёт слов в квитанцию | null | **MERGEABLE**: это уже не гейт; слить с formatGate как счётчик. Низкий приоритет — тройной замок дороже пользы |
| neg (check_neg_linter) | ACTIVE | «no X»-классы FAIL, юнит >3 слов WARN, якорь без POS-референса WARN | null | — |
| negBase (neg_v3_active + check_neg_hygiene) | ACTIVE | removed-классы WARN; паразит-гарды/приборы>2/цвет-волос/кап4 | null | **MERGE-ядро**: сюда слить negDressGuards (D-5) |
| copypaste | ACTIVE | 6-граммы ≥3 слотов FAIL, пары WARN, канон-экземпт счётчиком | null | — |
| crossBatch | ACTIVE | 6-граммы против 2 предыдущих сданных (WARN) | null | note содержит «банк конструкций — на паузе» (пarked автором 2026-10-31) — мёртвый пункт note, чистка docs |
| channels | ACTIVE | live/candidate/quotas/burn | null | — |
| registry | ACTIVE | коды в реестрах | null | — |
| posFloors | ACTIVE | milf/IP/имена ОС/приборы/metaWords В64/metaphorObjects В66 | test_metaphor_floor.py (metaphor), null в реестре | — |
| raceCast | ACTIVE | каст кинов (FAIL с T5-30, В40) | test_t529_lessons.py | — |
| burn | ACTIVE | сожжённые коды | null | — |
| header (check_floors + check_header) | ACTIVE | hardFloors/candle/antiWash в NEG (FAIL) + декларации шапки | test_gate_registry (тампер) | **NO-TOUCH**: тампер заперт; prune мёртвых 8 слов — только с вердиктом (D-6) |
| headerContract | ACTIVE | декларации шапки (WARN «молчание шумит») | null | — |
| movesGate | ACTIVE | ходы по ledger (износ/отставка) | null | — |
| storyCardsGate | ACTIVE | stories.md (пилот стал стандартом) | test_gates.py | — |
| formatGate | ACTIVE | POS ≥4 строк, NEG ≤3, кап 200 | null | — |
| corridorAudit | ACTIVE | поле Corridor (FAIL с T5-25, В33) | null | пересекается с yStamp-corridor-WARN и claimPhysics, но уровни разные (поле/вплетение/физика) — не merge, зафиксировать ownership |
| claimPhysics | ACTIVE | физика коридора A/B в POS (В31, WARN) | null | слой В31; перекрыт частично claimFact (В56) — держать: FAIL-решение по рецидиву за вердиктом |
| yCards | ACTIVE | R+ от Y-карт, стемы паттерна, дубли | null | — |
| yStamp (+eraGuard В52) | ACTIVE | вплетение 1:1 (FAIL с T5-25) | test_gate_registry (тампер), test_era_split ×16 | — |
| comboPose | ACTIVE | составные позы от карт-обёрток | null | — |
| conceptFlag | ACTIVE | концепт-визитка без физики (WARN) | null | — |
| negDressGuards | ACTIVE (WARN) | гарды одетости в R+ NEG | null | **MERGEABLE в negBase/negHygiene** (одна цель: паразит-NEG; D-5) |
| detailsGate | ACTIVE | ≥2 фишки-формы (В32) | null | — |
| paletteSkin | ACTIVE | палитра ≠ кожа (В36) | test_gates.py | — |
| yStack | ACTIVE | одежда держит класс карты | null | — |
| voltCore | ACTIVE | вольт-ядро/перемешивание (В39, FAIL) | test_t529_lessons | — |
| exquisiteMain | ACTIVE | EXQ в мейнах (В41, FAIL) | test_t529_lessons | — |
| expHypothesis | ACTIVE | EXP = полка гипотез (В42, FAIL) | test_t529_lessons | — |
| ratingTruth | ACTIVE | честность бейджа (В43, FAIL; калибровка 33/33 заперта) | test_t529_lessons, test_rating_laws_author | **NO-TOUCH словари**: калибровка T5-29 33/33 заперта в тестах |
| ratingMass | ACTIVE | R+-масса ≥14, PG-13=0 (В51, FAIL) | test_rating_mass.py | — |
| negCanonGuard | ACTIVE | именные фишки/канон-локи не в NEG (В55, FAIL с T5-35) | test_neg_canon_guard.py | — |
| voltRun | ACTIVE | второй тег-ран (В45, WARN) | test_volt_run.py | пересекается с claimFact-носителями; слои разные (ран vs факт) — держать до эскалации вердиктом |
| themeEcho | ACTIVE | тема-эхо ≥60% мейнов (В54, WARN) | test_theme_echo.py | — |
| k1Sense | ACTIVE | К-1 в карточках (WARN с T5-35) | test_k1_sense.py | — |
| claimFact | ACTIVE | fact-слой заявки R+ (В56, WARN; ретро 13/15) | test_claim_fact.py | — |
| nudeTruth | ACTIVE | literal-ню + В58 коллизии (FAIL с T5-37) | test_nude_truth.py | — |
| carrierTruth (+portfolio В63) | ACTIVE | данбоору-носители ≥2 (FAIL с T6-эры 36) | test_carrier_truth.py | — |
| specialCharter | ACTIVE | устав SO (FAIL) | test_special_charter.py | — |
| **skinCast** | **ACTIVE, ВНЕ ЗАМКА** | тёплая кожа × тёплая палитра (В48, WARN) | test_rating_laws_author | **FIX: добавить в замок** (D-1) |

### C.2 Явный no-touch список
- Тройной замок (gate-registry ↔ REQUIRED_GATES_KEYS ↔ gates.json): удаление/переименование секции требует синхронной правки 3 файлов + бампа версий (rules.sectionSetMustMatch, validate №2/№14, test_gate_registry.test_registry_loads_and_sections_match_required).
- Золотой прогон T5-27: PASS 0F/2W + sha. Любое изменение поведения гейтов на T5-27 (норма WARN, счётчики) роняет test_t5_27_passes_with_locked_verdict. Симуляция: резекция хрома-хвоста из negBase.always поднимает семантических гардов P01 T5-27 с 4 до **18** → масс-WARN → тест падает. Любая правка NEG-базы = перегон + новая квитанция + правка константы 2W — только вердиктом.
- `header` (check_floors): тампер-тест «изъятая флора → FAIL gate=floor» заперт на hardFloors-путь (loli).
- Словари ratingTruth (tapeEvidence/crotchFocus/handHold/strapOnly/bareClaim…): калибровка T5-29 33/33 и В61-ветки заперты тестами (test_rating_laws_author, test_carrier_truth:247,417).
- negCanonGuard.genericStop/colorStop: конфиг-пины test_neg_canon_guard (applyFrom/failFrom 35, tamper SO-20).
- carrierTruth.carriers + deadPoetic: тесты test_carrier_truth/test_volt_arsenal считают токены.
- receipt-поля (fact_label, y_stamp, rating_truth, neg_canon_guard, carrier_truth, claim_fact, skin_cast…): validate №14 + test_every_receipt_field_is_built.

### C.3 Избыточности (реальные, не мнимые)
1. **skinCast вне замка** — единственная структурная дыра (C.0).
2. **negDressGuards ↔ negHygiene** — два WARN-механизма одной цели (паразит-NEG в R+), два вызова, два словаря; mergeable на уровне кода без переименования секций.
3. **pos** — гейт-зомби (бюджет снят 2026-10-31): оставлен сознательно как счётчик; пометить в реестре label, не merge-ить файлами.
4. **hardFloors 17 записей при 9 живых** — 8 мёртвых слов (removed-классы) — читается раздутым; prune = ретро-поведенческое изменение.
5. **rating-recipes.json eternal_floors + neg_law** — DEADDATA (читателей нет), конфликт с negBase.conditional (topless) и с negBase v3 (anti_loli 9 vs база 5; candle_guard 8 vs база 2; face_guard 7 vs база 3).
6. **LAWS §10 дрейф** («30 юнитов» при 43; не упоминает В24/В48/X-гварды) — документ-долг.
7. **Пересечения рейтинг-стека** (corridorAudit/claimPhysics/ratingTruth/claimFact/nudeTruth/carrierTruth/voltRun — 7 гейтов на «R+ честен»): это СЛОИ, построенные вердиктами В31→В33→В43→В45→В56→В57→В61; каждый следующий калибровался на промахи предыдущего и не отменяет его FAIL-эру. Merge = переписывание оплаченных классов → запрещено LAWS §9 без вердикта. Единственная легальная консолидация — код-уровень (общая функция composition_report в квитанцию), секции не трогать.

### C.4 План слияния (минимальный риск)
- **Фаза 0 (data-only, поведение не меняет)**: D-1 skinCast в замок; D-3 архивация eternal_floors/neg_law; D-2 синк LAWS §10. Прогон: validate.py + полный unittest.
- **Фаза 1 (код-merge, секции сохранены)**: D-5 — check_neg_dress_guards становится правилом внутри check_neg_hygiene (один проход по слоту, один список WARN-ов; receipt-поле buffs.neg_dress_guards сохраняется). Тестов на negDressGuards нет (registry: test null) — риск низкий; золотой прогон T5-27 не трогается (гардов одетости в его NEG нет — проверено: экстра-юниты T5-27 не из списка dress-guards).
- **Фаза 2 (только вердиктом, пакетом с перегоном)**: D-4 prune условной карты (2girls/multiple girls/topless/nipples exposed) + D-5b хрома-хвост 14→2 с перегоном T5-27 (новая квитанция, правка константы 2W в test_gate_registry) + prune `3girls/extra girls` из живой практики. Итог: NEG-база 31 юнит (29 KEEP + desaturated + soft focus), минус ~12 токенов × каждый слот.
- **Фаза 3 (опционально, вердикт)**: prune 8 мёртвых слов hardFloors (с фиксацией в changelog, что ретро <12 теряет ретро-FAIL этих слов — история не переписывается, а эра объявлена).
- Отказ от merge: corridorAudit/claimPhysics/ratingTruth/claimFact/nudeTruth/carrierTruth/voltRun — не сливать (C.3.7); pos/claim/claimGate — не сливать (замок дороже).

---

## D. Рекомендованные диффы

**D-1 · FIX замка (r: LOW)** — устранить P0-дыру skinCast.
- `tools/validate.py` → REQUIRED_GATES_KEYS: добавить `"skinCast"` (рядом с эрой 1.20.0, комментарий «В48»).
- `specs/gate-registry.json` → gates[]: добавить строку `{"section":"skinCast","label":"жёлть-каст ловится до сдачи","impl":["check_skin_cast"],"receiptField":"skin_cast","test":"tests/python/test_rating_laws_author.py","owner":"MERCURY","note":"В48 (вердикт T5-33): совместность тёплая кожа × тёплая палитра — WARN с T5-34; NEG-база держит yellow skin/sallow skin"}`; бамп version 1.11.0→1.12.0.
- Проверки: `python3 tools/validate.py`; `python3 -m unittest discover -s tests/python`. Риск: ноль (гейт уже жив и тестируем).

**D-2 · DOC-синк (r: LOW)** — дрейф документации.
- `docs/LAWS.md` §10: «База (negBase.always, 30 юнитов)» → «43 юнита = safety-пол 5 (T5-13) + leak 4 + 1boy + candle/lamp + качество 6 + anti-wash core 3 + хрома-хвост 14 (R1, VERIFY) + В24-джанк 4 + X-гварды 2 + В48-жёлть 2»; пункт про условные гарды дополнить «карта спит (0 использований T5-33…37)».
- `docs/LAWS.md` §2.3: добавить «остаток класса (child/children/childish/chibi) — вне NEG» уже есть; сверить §10↔§2 (без правки законов).

**D-3 · DEADDATA-архивация (r: LOW)** — T4-легаси NEG-конфиги.
- `specs/rating-recipes.json` → `eternal_floors`, `neg_law`: добавить `"status":"archived-legacy-neg-v3"`-нот (или удалить блоки целиком). Читателей в tools/tests нет (проверено rg); мини-копия в mini-services/ecchi-oracle/taxonomy/source/ не трогается.
- Тесты: полный unittest (ничего не читает блоки). Риск: ноль, выигрыш — исчезает конфликт «topless запрещён vs легален».

**D-4 · CUT условной карты (r: MEDIUM — только вердиктом)** — доказанно мёртвые/противоречивые гарды.
- `specs/gates.json` → `negBase.conditional`: удалить ключи `2girls`, `multiple girls`, `topless`, `nipples exposed` (улика: T5-33 P33 «3girls/extra girls ×11 не сдержали рендер»; neg_law-конфликт; neg-self-shot A3). Оставить `see-through`, `wet clothes` (смежные В60/В61-носителям).
- Тесты: пинов conditional нет; прогон validate + unittest + золотой прогон. Риск: поведение не меняется (карта спит); риск — идеологический (удалять по закону №9 только вердиктом).

**D-5 · MERGE negDressGuards→negHygiene (r: LOW-MEDIUM)** — единый NEG-пайплайн.
- `tools/gates.py`: тело check_neg_dress_guards (gates.py:1504-1530) перенести в check_neg_hygiene как правило №6 (гарды одетости в R+ → WARN); вызов dispatch:3763 удалить; счётчик dress_caught сохранить для receipt-поля `buffs.neg_dress_guards` (validate №14).
- Секции negDressGuards в gates.json/реестре/REQUIRED НЕ трогать (замок цел). Тесты: полный unittest + золотой прогон (T5-27 чист: dress-гардов в его NEG нет — проверено).

**D-6 · (опционально, вердикт) prune hardFloors (r: MEDIUM)** — 8 мёртвых слов.
- `specs/gates.json` → `header.hardFloors`: удалить `exposed genitals, vulva, pubic hair, child, children, childish, chibi, milf` (пропускаются removed_neg_classes при batch≥12; ретро <12 теряет FAIL этих слов — объявить эру). Оставить 9 живых. Тампер-тест (loli) не задет.

**D-7 · (вердикт + перегон) хрома-хвост 14→2 (r: MEDIUM-HIGH)** — главная экономия.
- `specs/gates.json` → `negBase.always`: удалить `flat colors, muddy colors, dull, overexposed, underexposed, pastel colors, muted colors, gray palette, pale colors, white haze, milky fog, hazy` (12); оставить `desaturated, soft focus` как канон семейств; `always_note` обновить (31 юнит).
- ОБЯЗАТЕЛЬНО пакетом: перегон всех золотых партий (минимум T5-27) → новые квитанции → `tests/python/test_gate_registry.py` константа WARN-нормы (2 → новая) пересчитана вердиктом; прогон test_rating_laws_author (не пинит хвост — пинит только yellow-пару) — чисто.
- Симуляция на T5-27 показала: без перегона тест падает (семантических гардов P01 4→18 > кап 4).

**Порядок исполнения**: D-1 → D-2 → D-3 (немедленно, без вердикта) → D-5 (следующий спринт) → D-4/D-6/D-7 (одним вердиктом-пакетом с перегоном и новой квитанцией золотого прогона).

---

## Приложение: счётчики
- negBase.always: 43 → KEEP 29 / VERIFY 14 / CUT 0 (резекция v3 уже в removedClasses, 12 юнитов).
- Условные гарды: 6 → CUT 4 (все спят) / VERIFY-KEEP 2.
- Секции гейтов: 43 (42 в замке + skinCast) → FIX 1 (skinCast), MERGE 1 (negDressGuards→negHygiene), зомби 1 (pos), NO-MERGE 7 (рейтинг-стек слоёв В31…В61), DEADDATA 2 блока (rating-recipes eternal_floors + neg_law), DOC-дрейф 1 (LAWS §10).
- Топ-риски: (1) золотой прогон T5-27 запирает WARN-норму — любые правки negBase.always = вердикт + перегон; (2) skinCast вне замка — молчаливая смерть гейта; (3) X-гварды и safety-пол load-bearing (T5-33 P13, T5-13 тампер); (4) neg_law↔conditional конфликт «topless» — путает сборщика тест-горна; (5) удаление секций без тройной синхронизации = validate №2/№14 + test_gate_registry падают.
