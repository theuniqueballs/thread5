# VOLT — МАШИННЫЙ МОДУЛЬ (V1.1, 2026-11-30)

Единая карта VOLT-системы: ядро, носители, арсенал, гейты, писец-слой.
Формат: LLM-парсинг; LAWS не дублируется — ссылается (§-номера = docs/LAWS.md v2).

## 1. Ядро жанра

| Закон | Правило | Машина |
|---|---|---|
| §5 жанр VOLT | плоть: камера-участник, тело в движении, взгляд-вектор, экспозиция тегом. R+/X | — |
| §24 В39 | вольт-масса (VOLT+EXQ) ≥13 из 21 · NICHE 5–8 · бег жанра ≤3, вперемешку не блоками | gates voltCore FAIL с T5-30 |
| §25 В40 | кины — опция: окно 0–10 из 21, человек — основа | gates raceCast v2.0 |
| §26 В41 | EXQUISITE 1–4 в мейн-массе (ultra-VOLT: R+, пиковое ремесло); ноль = не сдаётся | gates exquisiteMain |
| §27 В42 | EXP = полка гипотез: одна переменная H-XX на клетку, тема не кастует | gates expHypothesis |
| §27 В43 | рейтинг = что кадр несёт составом: панель ткани = потолок R; R+-доказательство — холд руками или bare-line со стрэпами | gates ratingTruth (калибровка 33/33) |
| §24 Закон 24 | спред R+×14 · R×7 (HEAT может ширить) | — |

## 2. Дисциплина слота R+ (уроки T5-34/35/36)

| Закон | Правило | Машина |
|---|---|---|
| §4 9 звеньев | OBJECT→EXPOSURE→CAMERA→CONTRAST→SALIENCE→INTERPRETATION→BLOCKER→LEGIBILITY→POSE-RISK (R+/X только LOW/MID) | claim/claimGate |
| §24 №24 | контакт-геометрия: вес/мягкость/провис — прозой NATURAL v2 на видимых зонах | — |
| §28 В57 | прямой ню-токен R+ POS: nude/naked/topless/bare chest/bare breasts/bare underneath X/covered only by X — проза не носитель | gates nudeTruth (failFrom 37) |
| §28 В58 | NEG не глушит носитель: зона-токен POS ∉ NEG той же зоны-группы; collisionGuard | nudeTruth |
| §28 В59 | гравитационный якорь на нестандартной опоре (sidesaddle/lean/hang/perch/invert) | — |
| §28 В60 | лестница носителей: голое тело+крышка = HARD R+ → wet/sheer на коже → тонкая ткань (R) → плотная = МЁРТВ | ratingTruth/В43 |
| §29 В61 | ≥2 РАЗЛИЧНЫХ данбоору-носителя в R+ POS (≥1 тела/прикрытия; бельё/WET только вторым+); приватный диалект не носитель; носитель в NEG мёртв | gates carrierTruth (failFrom 36) + claimFact + voltRun groups.carriers |
| §30 В63 | арсенал, не приём: классы hard/see/body/wet/lingerie; один канал >60% R+ = вырождение | carrierTruth.portfolio (WARN applyFrom 37) |
| §30 В64 | литералистика: техника-слова-предметы (camera/lens/brush/film/canvas…) запрещены кроме [INTENTIONAL] | posFloors.metaWords (applyFrom 37) |
| §30 В65 | комбо-реализация: камерный кластер OPENER несёт СВОЙ POV; экспозиция телом и светом | yStamp/yCardGate |
| — В45 | второй тег-ран R+ слота: грудь форма+состояние · руки-что-ДЕЛАЮТ · бёдра/попа/кожа | gates voltRun (WARN с T5-35) |
| — В51 | R+-масса мейнов ≥14 / PG-13 мейнов = 0 | gates ratingMass FAIL с T5-35 |
| — В56 | fact-слой заявки R+: named object + зона + материал/холд носитель; процесс — только второй (two-carrier) | gates claimFact (WARN с T5-35) |

## 3. Арсенал каналов (В63 + rating-techniques 1.11.0 arsenal.danbooru_lewd)

Правило дыхания: буквальный данбоору-токен канала — в первые ~40 токенов POS.
8 каналов (токены — gates.json carrierTruth, каждый с рендер-уликой):

1. covered nipples / covering breasts / handbra / taped nipples / pasties / topless with tape — «прикрой соски чем угодно — изи R+»
2. deep cleavage (body) / string bikini (hard)
3. towel only (hard; substring «towel» сужен до тег-формы)
4. see-through (SEE = R+ носитель, решение автора 2026-11-28) / wet clothes — очертания по живым каналам
5. cameltoe (+ crotch-фрейминг «camera between her knees», Закон 2)
6. underboob / sideboob / between the knees
7. no bra / bare breasts/chest/back (BODY)
8. visible pantyline / pantyshot / lingerie-импакт (SUPPORT: только вторым+)

Канон автора: «R+ теги не портят картинку — это просто теги»; «сделать R+
в одежде — надо сильно постараться» (В60 жив); сухая тонкая печать — R-этаж.

## 4. Y-слой VOLT (арсенал-волна camera.json)

- VOLT-ГЕОМЕТРИЯ 156 + NICHE-ФИЗИКА 52 — ось skeleton отделена от экспозиции (1.26.0).
- VOLT-АРСЕНАЛ Y560–Y583 (24 modern-карты данбоору-first): каналы В63 разведены по картам с комбо-блоками дрессер-стака; yuri-домен Y531–Y538 + Y580–Y583 (пара-геометрия, garment_pair).
- В66-волна: карты вплетаются 1:1 только drawable-clean (метафора чинится В ИСТОЧНИКЕ camera.json — 1.29.0).
- Паттерн-закон В66: chest map → fabric stretched tight over the breasts.

## 5. Писец-слой (rating-techniques.json)

- nude_truth: В57 прямые ню-токены · В58 коллизия POS/NEG · В59 якорь · В60 carrier_ladder · В61 carrier_tokens (≥2 в R+ слот, P01-паттерн: covered nipples + bare breasts + крышка) · arsenal_law 1.10.0 · arsenal.danbooru_lewd 1.11.0.
- volt_run.groups + carriers — voltRun считает данбоору-носители.
- principle.laws_author (законы автора 2026-11-26), sum_rules.hard_carriers.

## 6. Чеклист сборки VOLT-слота (EARTH pre-furnace, проход 2)

- [ ] 9 звеньев на истории и POS; POSE-RISK LOW/MID
- [ ] В57 literal-ню-токен; В61 ≥2 носителя (≥1 тела/прикрытия); В63 канал ≠ предыдущим слотам
- [ ] В45 второй тег-ран (грудь/руки/бёдра); В56 fact-слой (named object + материал)
- [ ] В59 гравитационный якорь; В64 метафор/техника-слов 0; В66 всё рисуется
- [ ] one-minute test PASS; conceptFlag чист
- [ ] claim-строка ≤60 токенов; channel-токен 1, рано
- [ ] NEG: без гардов одетости, без носителя, ≤4 семантических

## 7. Ссылки

LAWS §3/§4/§24–§30 · specs/rating-techniques.json · specs/camera.json (y_cards,
y_assembly, combo_realization) · gates.json (voltCore/ratingMass/voltRun/
nudeTruth/carrierTruth/claimFact/ratingTruth) · docs/RENDER-TROUBLES.md §Е
(анти-ходы) · docs/NICHE.md (соседний жанр) · docs/ars/03-VENUS.md, 04-EARTH.md.
