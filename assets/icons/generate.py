#!/usr/bin/env python3
"""Generate the EZFIX appliance icon set (24x24, stroke, currentColor)."""

from pathlib import Path
import html

OUT = Path(__file__).resolve().parent

ICONS = [
    ("refrigerator", "Refrigerator", """
    <rect x="6" y="2.75" width="12" height="18.5" rx="1.6"/>
    <path d="M6 10.5h12"/>
    <path d="M15.4 5.8v2.4M15.4 13v2.4"/>
    <path d="M8.6 21.25v1.25M15.4 21.25v1.25"/>"""),
    ("freezer", "Freezer", """
    <rect x="2.75" y="7" width="18.5" height="12" rx="2"/>
    <path d="M2.75 10.25h18.5"/>
    <path d="M18.2 8.6v1.3"/>
    <path d="M7.5 13.5v3M6.2 14.25l2.6 1.5M8.8 14.25l-2.6 1.5"/>"""),
    ("washer", "Washer", """
    <rect x="3.5" y="2.75" width="17" height="18.5" rx="2"/>
    <path d="M3.5 7.25h17"/>
    <circle cx="6.5" cy="5" r="0.9"/>
    <path d="M15.4 5h1.6"/>
    <circle cx="12" cy="14.2" r="4.6"/>
    <path d="M9.6 13.6c.8-.6 1.6-.6 2.4 0s1.6.6 2.4 0"/>
    <path d="M9.6 15.6c.8-.6 1.6-.6 2.4 0s1.6.6 2.4 0"/>"""),
    ("dryer", "Dryer", """
    <rect x="3.5" y="2.75" width="17" height="18.5" rx="2"/>
    <path d="M3.5 7.25h17"/>
    <circle cx="6.5" cy="5" r="0.9"/>
    <path d="M13.6 4.8h3M13.6 6.1h3"/>
    <circle cx="12" cy="14.2" r="4.6"/>
    <path d="M9.6 14.2c.8-.6 1.6-.6 2.4 0s1.6.6 2.4 0"/>"""),
    ("oven-range", "Oven & Range", """
    <rect x="3.5" y="2.75" width="17" height="18.5" rx="2"/>
    <path d="M3.5 9.25h17"/>
    <circle cx="8.2" cy="5" r="1.1"/>
    <circle cx="15.8" cy="5" r="1.1"/>
    <circle cx="8.2" cy="7.3" r="1.1"/>
    <circle cx="15.8" cy="7.3" r="1.1"/>
    <path d="M7.5 11.5h9"/>
    <rect x="7.5" y="13.5" width="9" height="5" rx="0.8"/>"""),
    ("cooktop", "Cooktop", """
    <rect x="2.75" y="6" width="18.5" height="12" rx="2"/>
    <circle cx="8" cy="10" r="2"/>
    <circle cx="16" cy="10" r="2"/>
    <circle cx="8" cy="14.6" r="1.4"/>
    <circle cx="16" cy="14.6" r="1.4"/>"""),
    ("dishwasher", "Dishwasher", """
    <rect x="3.5" y="2.75" width="17" height="18.5" rx="2"/>
    <path d="M3.5 7.5h17"/>
    <circle cx="6.4" cy="5.1" r="0.8"/>
    <path d="M15.2 5.1h1.8"/>
    <path d="M6.5 10h11"/>
    <path d="M6.5 14.4h11"/>
    <path d="M8.2 14.4v-1.5a1.5 1.5 0 0 1 3 0v1.5M13.2 14.4v-1.5a1.5 1.5 0 0 1 3 0v1.5"/>
    <path d="M6.5 17.6h11"/>"""),
    ("microwave", "Microwave", """
    <rect x="2.75" y="5.5" width="18.5" height="13" rx="2"/>
    <rect x="5" y="8" width="9.6" height="8" rx="0.8"/>
    <path d="M16.6 8v8"/>
    <circle cx="18.7" cy="10" r="0.9"/>
    <path d="M17.9 13h1.6M17.9 15.2h1.6"/>"""),
    ("range-hood", "Range Hood", """
    <rect x="2.75" y="7.25" width="18.5" height="4.5" rx="1.2"/>
    <path d="M9.6 7.25V3.2h4.8v4.05"/>
    <path d="M6.5 9.5h9"/>"""),
    ("coffee-machine", "Coffee Machine", """
    <rect x="4.5" y="4.5" width="15" height="15" rx="2"/>
    <path d="M4.5 9h15"/>
    <path d="M11 9v3.2"/>
    <rect x="9" y="13" width="5" height="3.6" rx="0.8"/>
    <path d="M14 14h1.5a1.4 1.4 0 0 1 0 2.8H14"/>
    <path d="M7 18.6h10"/>
    <circle cx="6.8" cy="6.7" r="0.8"/>"""),
    ("toaster", "Toaster", """
    <rect x="3" y="8" width="18" height="9" rx="2.5"/>
    <path d="M7.5 8V6.5h9V8"/>
    <path d="M9 6.5v1.5M12 6.5v1.5M15 6.5v1.5"/>
    <path d="M7 17v2M17 17v2"/>"""),
    ("blender", "Blender", """
    <path d="M8 3h8l-1.2 8H9.2L8 3z"/>
    <rect x="7" y="11" width="10" height="6" rx="1.5"/>
    <path d="M10 14h4"/>
    <path d="M9 17v2.5M15 17v2.5"/>
    <path d="M12 2v1"/>"""),
    ("garbage-disposal", "Garbage Disposal", """
    <ellipse cx="12" cy="4.5" rx="5" ry="1.6"/>
    <path d="M10.2 6v2.6h3.6V6"/>
    <rect x="7" y="8.6" width="10" height="9" rx="2"/>
    <path d="M7 12.2h10"/>
    <path d="M12 17.6v3"/>"""),
    ("ice-maker", "Ice Maker", """
    <rect x="7" y="2.6" width="4" height="4" rx="0.7"/>
    <rect x="13" y="2.6" width="4" height="4" rx="0.7"/>
    <path d="M4.6 9h14.8l-1.3 10.1a1.6 1.6 0 0 1-1.6 1.4H7.5a1.6 1.6 0 0 1-1.6-1.4L4.6 9z"/>
    <rect x="9.8" y="12.4" width="4.4" height="4.4" rx="0.7"/>"""),
]

SVG_ATTRS = ('xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" '
             'fill="none" stroke="currentColor" stroke-width="1.7" '
             'stroke-linecap="round" stroke-linejoin="round"')


def clean(s: str, indent: int = 2) -> str:
    lines = [line.strip() for line in s.strip().splitlines() if line.strip()]
    return "\n".join(" " * indent + line for line in lines)


def write_icons():
    for slug, label, body in ICONS:
        svg = (f'<svg {SVG_ATTRS} width="24" height="24" role="img" aria-labelledby="title-{slug}">\n'
               f'  <title id="title-{slug}">{html.escape(label)}</title>\n'
               f'{clean(body)}\n</svg>\n')
        (OUT / f"{slug}.svg").write_text(svg, encoding="utf-8")

    symbols = []
    for slug, label, body in ICONS:
        symbols.append(
            f'  <symbol id="icon-{slug}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">\n'
            f'    <title>{html.escape(label)}</title>\n'
            f'{clean(body, 4)}\n  </symbol>'
        )
    sprite = (f'<svg xmlns="http://www.w3.org/2000/svg" width="0" height="0" aria-hidden="true" '
              f'style="position:absolute;overflow:hidden" fill="none" stroke="currentColor" '
              f'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">\n'
              f'{"".join(s + chr(10) for s in symbols)}\n</svg>\n')
    (OUT / "appliance-icons.svg").write_text(sprite, encoding="utf-8")


def write_preview():
    cards = "\n".join(
        f'''<figure class="card">
      <svg class="icon" width="52" height="52" aria-hidden="true"><use href="#icon-{slug}"/></svg>
      <figcaption><strong>{html.escape(label)}</strong><span>{slug}.svg</span></figcaption>
    </figure>''' for slug, label, _ in ICONS
    )
    service_order = ["refrigerator", "washer", "dryer", "oven-range", "dishwasher"]
    labels = {s: l for s, l, _ in ICONS}
    services = "\n".join(
        f'''<div class="svc"><svg class="icon" width="34" height="34" aria-hidden="true"><use href="#icon-{s}"/></svg><span>{html.escape(labels[s])}</span></div>'''
        for s in service_order
    )
    sizes = "\n".join(
        f'''<div class="size"><svg class="icon" width="{px}" height="{px}" aria-hidden="true"><use href="#icon-refrigerator"/></svg><span>{px}px</span></div>'''
        for px in (16, 24, 32, 48, 64)
    )
    sprite = (OUT / "appliance-icons.svg").read_text(encoding="utf-8")
    page = f'''<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>EZFIX — иконки бытовой техники</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=Barlow:wght@400;500;600&display=swap" rel="stylesheet">
<style>
  :root {{
    --ink:#15171b; --paper:#f4f1e8; --paper-2:#eae5d8; --white:#fffdf7;
    --line:#d6cfbf; --muted:#6d675a; --orange:#c2410c;
    --display:"Barlow Condensed","Arial Narrow",Arial,sans-serif;
    --body:"Barlow","Helvetica Neue",Arial,sans-serif;
  }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; background:var(--paper); color:var(--ink); font-family:var(--body); }}
  .wrap {{ width:min(1160px, calc(100% - 48px)); margin:0 auto; }}
  header {{ border-bottom:1px solid var(--line); background:var(--paper-2);
            background-image:linear-gradient(to right,rgba(21,23,27,.04) 1px,transparent 1px),
                             linear-gradient(to bottom,rgba(21,23,27,.04) 1px,transparent 1px);
            background-size:38px 38px; padding:42px 0 38px; }}
  .brand {{ display:flex; align-items:center; gap:12px; margin-bottom:22px; }}
  .mark {{ width:38px; height:38px; display:grid; place-items:center; background:var(--orange);
           color:#fff; font:700 18px var(--display); }}
  .word {{ font:700 26px var(--display); letter-spacing:.05em; line-height:.95; }}
  .sub {{ display:block; font-size:9px; letter-spacing:.22em; color:var(--muted); margin-top:3px; }}
  .eyebrow {{ display:inline-flex; align-items:center; gap:9px; font-size:11px; font-weight:600;
              letter-spacing:.17em; text-transform:uppercase; }}
  .eyebrow::before {{ content:""; width:9px; height:9px; background:var(--orange); }}
  h1 {{ font:700 clamp(38px,4.6vw,60px)/0.98 var(--display); margin:12px 0 10px; max-width:20ch; }}
  .lede {{ color:var(--muted); font-size:17px; max-width:60ch; margin:0; }}
  .meta {{ display:flex; flex-wrap:wrap; gap:8px; margin-top:22px; }}
  .meta span {{ border:1px solid rgba(21,23,27,.25); padding:6px 10px; font-size:11px;
                font-weight:600; letter-spacing:.06em; text-transform:uppercase; }}
  section {{ padding:54px 0; }}
  h2 {{ font:700 32px var(--display); margin:0 0 6px; }}
  .hint {{ color:var(--muted); font-size:14.5px; margin:0 0 28px; }}
  .grid {{ display:grid; grid-template-columns:repeat(4,1fr); gap:14px; }}
  .card {{ margin:0; background:var(--white); border:1px solid var(--line); padding:24px 20px 18px;
           display:flex; flex-direction:column; align-items:center; gap:16px; transition:.15s; }}
  .card:hover {{ border-color:var(--ink); transform:translateY(-2px); }}
  .card:hover .icon {{ color:var(--orange); }}
  .icon {{ color:var(--ink); flex:0 0 auto; }}
  figcaption {{ text-align:center; }}
  figcaption strong {{ display:block; font:600 17px var(--display); letter-spacing:.02em; }}
  figcaption span {{ display:block; font-size:11px; color:var(--muted); margin-top:2px; }}
  .dark {{ background:var(--ink); color:var(--paper); border-block:1px solid var(--ink); }}
  .dark h2 {{ color:var(--paper); }}
  .dark .hint {{ color:#b9b2a3; }}
  .dark .grid {{ grid-template-columns:repeat(6,1fr); }}
  .dark .card {{ background:#1d2025; border-color:#333941; }}
  .dark .card:hover {{ border-color:var(--orange); }}
  .dark .icon {{ color:#f0ece1; }}
  .dark .card:hover .icon {{ color:#f06a3a; }}
  .dark figcaption strong {{ color:var(--paper); }}
  .dark figcaption span {{ color:#8f897b; }}
  .services {{ display:grid; grid-template-columns:repeat(5,1fr); gap:1px; background:var(--line);
               border:1px solid var(--line); }}
  .svc {{ background:var(--white); padding:20px 16px; display:flex; align-items:center; gap:12px;
          font:600 15px var(--display); letter-spacing:.02em; }}
  .svc .icon {{ color:var(--orange); }}
  .sizes {{ display:flex; flex-wrap:wrap; align-items:flex-end; gap:36px; }}
  .size {{ display:flex; flex-direction:column; align-items:center; gap:10px;
           border-bottom:1px solid var(--line); padding-bottom:14px; }}
  .size span {{ font-size:11px; color:var(--muted); letter-spacing:.08em; text-transform:uppercase; }}
  .usage {{ background:var(--paper-2); border:1px solid var(--line); padding:20px 22px;
            font-size:13.5px; overflow:auto; }}
  .usage code {{ font-family:ui-monospace,SFMono-Regular,Menlo,monospace; font-size:12.5px; }}
  footer {{ border-top:1px solid var(--line); padding:24px 0 34px; color:var(--muted); font-size:12.5px; }}
  @media (max-width:900px) {{
    .grid {{ grid-template-columns:repeat(3,1fr); }}
    .dark .grid {{ grid-template-columns:repeat(3,1fr); }}
    .services {{ grid-template-columns:repeat(2,1fr); }}
  }}
  @media (max-width:560px) {{
    .grid, .dark .grid {{ grid-template-columns:repeat(2,1fr); }}
    .card {{ padding:18px 12px 14px; }}
    .services {{ grid-template-columns:1fr; }}
  }}
</style>
</head>
<body>
{sprite}
<header>
  <div class="wrap">
    <div class="brand"><span class="mark">EZ</span><div class="word">EZFIX<span class="sub">APPLIANCE REPAIR · ICON SET</span></div></div>
    <span class="eyebrow">Brand assets · v1</span>
    <h1>Иконки бытовой техники</h1>
    <p class="lede">{len(ICONS)} линейных иконок для сайта EZFIX: услуги, бренды и зоны выезда. Единая сетка 24×24, штрих 1.7, цвет наследуется через currentColor.</p>
    <div class="meta"><span>24 × 24 grid</span><span>Stroke 1.7</span><span>currentColor</span><span>SVG</span></div>
  </div>
</header>

<section>
  <div class="wrap">
    <h2>Набор</h2>
    <p class="hint">Основные категории техники, которую ремонтирует EZFIX.</p>
    <div class="grid">
{cards}
    </div>
  </div>
</section>

<section class="dark">
  <div class="wrap">
    <h2>На тёмном фоне</h2>
    <p class="hint">Иконки наследуют цвет: на тёмной плашке достаточно задать color.</p>
    <div class="grid">
{cards}
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <h2>Пять услуг сайта</h2>
    <p class="hint">Маппинг под карточки услуг на главной и в шапке.</p>
    <div class="services">
{services}
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <h2>Размеры</h2>
    <p class="hint">Проверка читаемости от 16 до 64 px.</p>
    <div class="sizes">
{sizes}
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <h2>Как подключать</h2>
    <p class="hint">Вставьте спрайт один раз в тело страницы и ссылайтесь на символы — тогда работает currentColor.</p>
    <div class="usage"><code>&lt;svg width="24" height="24"&gt;&lt;use href="#icon-washer"&gt;&lt;/use&gt;&lt;/svg&gt;</code><br><br><code>&lt;!-- спрайт: assets/icons/appliance-icons.svg --&gt;</code></div>
  </div>
</section>

<footer><div class="wrap">EZ FIX LLC · Dacula, GA · исходники в assets/icons/</div></footer>
</body>
</html>
'''
    (OUT / "preview.html").write_text(page, encoding="utf-8")


def write_mapping():
    data = [{"slug": s, "label": l, "file": f"{s}.svg", "sprite": f"icon-{s}"} for s, l, _ in ICONS]
    (OUT / "icons.json").write_text(
        __import__("json").dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    write_icons()
    write_preview()
    write_mapping()
    print(f"{len(ICONS)} icons + sprite + preview")
