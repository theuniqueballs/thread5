# MOTION-B10 - анимация B-10 · hover-лупы заставки · v1

> **Собран полным паком с рождения, под ЗАКОН БОБОВ** (вердикт автора
> 2026-11-04: ~2000 бобов ушли на один луп из-за перегруженного промпта на
> B-04). Один пресет = ОДНО движение (плюс максимум одно сопутствующее:
> дыхание). Камера стоит мёртво - push-in живёт в банке, по вердикту
> автора. Меньше движений = дешевле прогон = меньше плывуна. Для Ana
> движения «стойковые»: дыхание, хвост, крылья, записка - никакой сложной
> хореографии; её физика - сдержанность, которая чуть-чуть выдаёт себя.
>
> **Корневой закон B-07:** ни один пресет не описывает язык - только
> физику. Пропов в промптах нет.
>
> **Переходов двухкадровки НЕТ:** кадра А (SO-AV) не существует - дорожка
> SO не заказана автором (бриф 2026-12-03). Лупы ниже - заставка из одного
> кадра. Если титульник будет заказан: ST-01 «Reception shift» (IE-B10) -
> кандидат кадра Б; тогда добавить переходный пресет по стандарту
> (B-08/B-09) и собрать луп в порядке «кадр А → кадр Б → луп».
>
> Как работает: готовый рендер + промпт отсюда уходят вместе в
> img2video-нейронку. На выходе - короткий почти-луп: на заставке при
> наведении мышки она слегка двигается. База и анти-морф-хвост вшиты в
> каждый пресет - скопировал → вставил → запустил. Кадр-источник остаётся
> статичным стоп-краном: луп делается ИЗ рендера, а не вместо него.
>
> **Хвост, крылья и веера-плавники в видео:** фирменная физика B-10, но
> хвосты/крылья/плавники в видео-нейронках плывут, как жидкости (урок
> хвостов B-08): пресеты помечены рискованными, поплыло - откат на
> «Дыхание». Пресет «Записка» применим только к кадрам, где записка в
> поле (ST-02/ST-03 из IE-B10) - руки в видео рискованнее всего.

## BASE
```
3d model, no 2d
```

## TAIL
```
seamless loop, subtle motion only, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## NEG
```
morphing, warping, melting, face distortion, extra fingers, deformed hands, extra limbs, body rotation, walking, scene change, background change, zoom out, fast movement, jumping, text, watermark, logo, glitch
```

## PRESET · Дыхание (луп заставки, дефолт)
> Самый дешёвый и самый безопасный: грудь дышит, всё остальное стоит.
> Сдержанность в покое.
```
3d model, no 2d, subtle idle animation, chest rises and falls with calm breathing, seamless loop, subtle motion only, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## PRESET · Хвост (сигнатура, риск)
> Одно движение: кончик плавникового тил-золотого хвоста закругляется
> один раз, медленно - тело выдаёт то, что голос держит ровно. Рот и
> глаза НЕ двигаются. Рискованно: хвосты плывут; поплыло - откат на
> «Дыхание».
```
3d model, no 2d, subtle idle animation, the tip of her finned teal-gold tail curls once, slowly, chest rises and falls with calm breathing, seamless loop, subtle motion only, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## PRESET · Крылья (сигнатура, риск)
> Одно движение: края сложенных циан-тил крыльев оседают на долю и
> замирают - «сдержалась». Рискованно: крылья плывут; поплыло - откат
> на «Дыхание».
```
3d model, no 2d, subtle idle animation, the edges of her folded cyan-teal wings settle a fraction and hold, chest rises and falls with calm breathing, seamless loop, subtle motion only, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## PRESET · Записка (сигнатура, риск: руки)
> Одно движение: большой палец прижимает сложенную записку к столу
> плоско, один раз, медленно - руки всегда найдут работу, пока голос
> собирается. Только для кадров с запиской в поле (ST-02/ST-03). Руки в
> видео рискованнее всего; поплыло - откат на «Дыхание».
```
3d model, no 2d, subtle idle animation, her thumb presses the small folded note flat against the desk once, slowly, chest rises and falls with calm breathing, seamless loop, subtle motion only, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## PRESET · Блинк (тише всех)
> Одно движение: один медленный блинк - единственное движение лица.
> Самый безопасный пресет для крупных планов.
```
3d model, no 2d, subtle idle animation, she blinks once, slowly, chest rises and falls with calm breathing, seamless loop, subtle motion only, everything else stays still, no morphing, face stays consistent, no distortion, no camera shake
```

## BANK
> Банк - для сборки своего пресета из фраз (база + выбранное движение +
> хвост). Закон бобов: выбирай 1-2 движения, камера по умолчанию мёртвая
> (push-in - только по вердикту автора).
- chest rises and falls with calm breathing | грудь дышит спокойно - сопутствующее по умолчанию
- chest rises and falls a little slower, like the end of a long shift | дыхание медленнее - конец длинной смены
- the tip of her finned teal-gold tail curls once, slowly | кончик хвоста закругляется раз - «тело выдаёт» (риск)
- her tail settles against the floor and goes still | хвост ложится к полу и замирает - «сказано» (риск)
- the edges of her folded cyan-teal wings settle a fraction and hold | края крыльев оседают на долю - «сдержалась» (риск)
- her wings shiver once, then hold | крылья вздрагивают раз и держат - «вопрос попал» (риск)
- the cyan fin-fans at her head rise one slow breath and settle | веера-плавники поднимаются на вдох и ложатся - «заметила» (риск)
- the cyan fin-fans fold flat and hold | веера прижимаются и остаются - «нажали» (риск)
- her thumb presses the folded note flat against the desk, once | большой палец прижимает записку - «голос собирается» (риск: руки)
- she folds the note one corner smaller, slowly | сгиб записки ещё меньше - «руки нашли работу» (риск: руки; только кадры с запиской)
- she aligns the gold pen parallel to the ledger edge | выравнивает перо к кромке - «перед трудным» (риск: руки)
- her thumb smooths the pale lilac ribbon at her throat | большой палец разглаживает ленту - «собраться» (риск: руки)
- she blinks once, slowly | один медленный блинк - самое безопасное движение лица
- the warm lamp glow on the desk flickers faintly | лампа стойки чуть мерцает - АТМОСФЕРА, НЕ ДВИЖЕНИЕ: в пресеты не брать, только фон (закон бобов)
- very slow gentle camera push-in | очень медленный мягкий наезд камеры - только по вердикту автора
- camera stays completely still | камера стоит мёртво - двигается только она (дефолт)
