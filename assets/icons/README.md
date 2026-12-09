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

Набор пока **не подключён** к страницам сайта — лежит в проекте для следующего этапа. При внедрении менять `build.py` (шапка, карточки услуг), а не отдельные HTML-файлы.

Иконки оригинальные, сделаны для EZ FIX LLC; сторонние библиотеки не используются.
