# EZFIX — иконки бытовой техники

Набор из 12 линейных SVG-иконок для сайта EZFIX. Сделан под текущую палитру и типографику проекта: тонкий штрих, скругления, цвет наследуется от текста.

- Сетка: **24 × 24**
- Штрих: **1.7**, round caps / round joins
- Цвет: `currentColor` (в инлайн-использовании), без заливки
- Формат: отдельные SVG + спрайт `<symbol>`
- Рабочий диапазон: 24–64 px, оптимально 32–48 px

## Файлы

| Файл | Что на иконке |
|---|---|
| `refrigerator.svg` | холодильник |
| `freezer.svg` | морозильный ларь |
| `washer.svg` | стиральная машина |
| `dryer.svg` | сушильная машина |
| `oven-range.svg` | плита с духовкой |
| `cooktop.svg` | варочная панель |
| `dishwasher.svg` | посудомоечная машина |
| `microwave.svg` | микроволновка |
| `range-hood.svg` | вытяжка |
| `coffee-machine.svg` | кофемашина |
| `toaster.svg` | тостер |
| `blender.svg` | блендер |

Дополнительно:
- `appliance-icons.svg` — спрайт со всеми `<symbol id="icon-…">`
- `preview.html` + `preview.png` — витрина набора (светлая/тёмная тема, размеры, маппинг услуг)
- `icons.json` — машинный список slug / label / file / sprite id
- `generate.py` — генератор: правишь фигуры в одном месте, запускаешь `python3 generate.py`

## Как подключать

### 1. Инлайн-спрайт (рекомендуется)

Один раз вставить содержимое `appliance-icons.svg` в тело страницы (или в шаблон), затем использовать:

```html
<svg width="24" height="24" aria-hidden="true"><use href="#icon-washer"></use></svg>
```

Так работает `currentColor`: иконка красится через `color` родителя.

### 2. Отдельный файл

```html
<img src="/assets/icons/washer.svg" width="24" height="24" alt="">
```

`<img>` всегда отрисует иконку чёрной — для перекраски нужен CSS mask:

```css
.icon {
  display: inline-block;
  width: 24px; height: 24px;
  background: currentColor;
  -webkit-mask: url("/assets/icons/washer.svg") center / contain no-repeat;
  mask: url("/assets/icons/washer.svg") center / contain no-repeat;
}
```

## Маппинг под услуги сайта

| Услуга | Иконка |
|---|---|
| Refrigerator Repair | `refrigerator.svg` |
| Washer Repair | `washer.svg` |
| Dryer Repair | `dryer.svg` |
| Oven & Stove Repair | `oven-range.svg` |
| Dishwasher Repair | `dishwasher.svg` |

Для брендов и городов иконки не нужны — там работают текст и типографика.

## Правки

```bash
cd assets/icons
python3 generate.py      # пересоберёт SVG, спрайт, preview.html, icons.json
```

Фигуры лежат в списке `ICONS` в `generate.py`: slug, подпись и SVG-примитивы. После правки пересобрать и обновить `preview.png` (скриншот `preview.html`).

## Статус

Набор **подключён** к страницам сайта (декабрь 2026). Спрайт вставляется инлайном в каждую страницу из `build.py` (`SPRITE` + `icon()`), поэтому иконки наследуют `currentColor`. Где стоят:

- карточки услуг на главной и в `services/index.html` — по одной иконке на услугу;
- шапка страниц услуг (`page_hero(icon_name=…)`);
- чипы «какие машины обслуживаем» в шапке страниц брендов (`page_hero(icons=…)`, маппинг `BRAND_ICONS`);
- блок «If it plugs in, ask» в `services/index.html` — остальные 7 иконок (`OTHER_ICONS`);
- список Repairs в подвале — 16 px.

Правки вносить в `build.py` и `assets/styles.css`, затем `python3 build.py`. Отдельные HTML-файлы не редактировать — они перезаписываются генератором.

Иконки оригинальные, сделаны для EZ FIX LLC; сторонние библиотеки не используются.
