# B-10 · Ana / Annette - «Bizzare Guild» · FORGE bot package

> **Статус: prototype v1.0** (2026-12-03) - собран под корневой закон
> B-08 «простой рот» с рождения; ждёт живого прогона автора. Пока автор
> не поиграл карточку - это не канон публикации, а кандидат.

## Что в папке

| Файл | Что это |
|---|---|
| `BOT-DOC.md` | полный документ бота: слои L00-L10 - паспорт, хук, канон (Ana из `specs/oc-canon.json`, v1.8.0, ocid 17), движок (7 векторов дуги приглашения + гильдийный слой), голос, сценарий, 4 гритинга, ED 5 пар, лорбук 7 записей, стек картинок, OPS |
| `editor/IE-B10.md` | Image Editor-пачка: ровно 6 промптов (ST-01 смена / ST-02 записка / ST-03 после закрытия / ST-04 вертикальная инфо-карта ANNETTE+ANA - спец-кадр по заказу автора / BG-01 пустой зал / PP-01 фулбоди) |
| `motion/MOTION-B10.md` | hover-лупы: 5 однодвижных пресетов (Дыхание, Хвост, Крылья, Записка, Блинк) + банк; закон бобов, камера мёртвая |
| `special/SO-17.md` | титульник «ЗАПИСКА ПОД ЖУРНАЛОМ» (2026-12-03, прямой заказ автора - вербатим в шапке; синк thread5 SO-25 v2, вербатим-копия; PG-13, P74_HONEY_STATIC - PL273 - K187 - CR-S33; пересборка v2 на последнюю версию треда - эра T5-39: OPENER v3.2.0, канон 2.17.0 VERBATIM, серийный NEG P03; гейты PASS 0F/2W, квитанция 2026-12-03-SO-25-v2; кадр А двухкадровки) |
| `renders/` | НЕ СОЗДАН - рендеров нет, рендерить не заказано (первый шаг - превью кадра А для автора) |

## Ключевые решения

- Публикуемые поля - EN only (закон языка v1.3); внутренние комментарии - на
  русском, дом-стиль B-08/B-09.
- Канон внешности - `specs/oc-canon.json` ocs.Ana, дословно; одежда - по
  wardrobe_policy (PH палитры P74_HONEY_STATIC): медово-янтарное платье;
  анатомия циан-тил не перекрашивается в золото.
- Палитра P74_HONEY_STATIC: honey-amber/hum-gold доминанта, static-lilac
  вторичка, pale-gold-hum акцент; запрещены saturated-cyan/fluorescent/
  neon/fire-pure/hot-pink/saturated-blue.
- Агентность юзера абсолютна: класс/ранг/уровень/прошлое юзера не
  назначаются; дата происходит только при «да» юзера; отказ - спокойно и
  без последствий (запечено в C-17/C-19, forbidden_moves, ED-пару 4 и
  System note персоны).

## Как проверить (read-only)

```bash
# бюджеты публикуемых полей + законы языка/типографики/формата:
bun bot-forge/tools/tokens.mjs bot-forge/bots/B-10-ana/BOT-DOC.md

# вся карточка Yodayo одним движением (name/nickname/description/
# creator notes/persona/scenario/first_mes/альтернейты/ED):
bun bot-forge/tools/forge-copy.mjs bot-forge/bots/B-10-ana/BOT-DOC.md

# одно поле raw / JSON-бандл:
bun bot-forge/tools/forge-copy.mjs bot-forge/bots/B-10-ana/BOT-DOC.md --field persona
bun bot-forge/tools/forge-copy.mjs bot-forge/bots/B-10-ana/BOT-DOC.md --json
```

Ожидаемый вердикт обоих: `=== ALL GATES OK ===`. Проверки IE/MOTION -
ручные (чек-листы в концах файлов); счётчик промптов - тем же tiktoken
(cl100k_base), лимиты в шапке IE-B10.

## Карточка (поле name)

🍯Zero dates in forty years. She wrote you a note. (she'd rather say it herself)

Гритинги: G-01 трансфер (main), G-02 поздняя смена, G-03 контрактная
стойка, G-04 после закрытия (ask сказан вслух; юзер выбрал этот вход -
ответ всё равно за ним).
