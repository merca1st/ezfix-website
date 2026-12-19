#!/usr/bin/env python3
"""Static site generator for the EZ FIX Appliance Repair website mockup.

Run:  python3 build.py
Output: index.html, services/, brands/, areas/, combo pages at the repo root,
sitemap.xml and robots.txt. Everything is plain HTML/CSS/JS — no runtime deps.
"""

import hashlib
import html
import json
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE_URL = "https://ezfixpro.net"
TODAY = date.today().isoformat()

E = lambda s: html.escape(str(s), quote=True)

# Long-form local copy lives in content/local_pages.py, written separately from
# this generator. The build must run even when that module is absent or half
# written, so every consumer below treats an empty dict as "no extra copy".
try:
    from content.local_pages import CITY_CONTENT, GWINNETT
except Exception:  # noqa: BLE001 - optional at build time
    CITY_CONTENT, GWINNETT = {}, {}

# Curated Google review excerpts, same deal: optional.
try:
    from content.reviews import PROFILE_URL, RATING, COUNT, REVIEWS
except Exception:  # noqa: BLE001
    PROFILE_URL, RATING, COUNT, REVIEWS = "", "", 0, []

# Long-form brand copy (three paragraphs, error codes and two extra FAQs per
# brand) lives in content/brand_pages.py, written separately from this
# generator. Same deal as local_pages: the build must run when the module is
# absent or half written, so a brand with no module entry falls back to its
# inline tagline/intro/issues and the extra sections are not rendered.
try:
    from content.brand_pages import BRAND_CONTENT
except Exception:  # noqa: BLE001 - optional at build time
    BRAND_CONTENT = {}

# Long-form service copy (blurb, intro, 10 symptoms, 3 paragraphs and 4 FAQs)
# lives in content/service_pages.py, written separately from this generator.
# The 5 original services keep their inline copy above; the 7 newer ones have
# no inline text and are skipped (with one warning) until the module supplies
# it, so the build never crashes on a missing or half-written module.
try:
    from content.service_pages import SERVICE_CONTENT
except Exception:  # noqa: BLE001 - optional at build time
    SERVICE_CONTENT = {}

BUSINESS = {
    "name": "EZ FIX Appliance Repair",
    "legal": "EZ FIX LLC",
    "phone_display": "(404) 918-7021",
    "phone_href": "+14049187021",
    "email": "ezfixpro@gmail.com",
    "city": "Dacula",
    "state": "GA",
    "zip": "30019",
    "hours": "Mon–Sat, 8am–7pm",
    "fee": "65–75",
    "warranty": "90-day",
}

SERVICES = [
    {
        "slug": "refrigerator",
        "name": "Refrigerator",
        "lower": "refrigerator",
        "blurb": "Sealed system, ice makers, defrost and control boards.",
        "intro": "A refrigerator that's warm by morning is an emergency — food, medication, a household on hold. We repair sealed systems, ice makers, defrost heaters, thermistors and control boards on French-door, side-by-side, top-freezer and built-in units. The technician tests pressures and temperatures on site instead of guessing from an error code.",
        "symptoms": [
            "Not cooling — fridge warm, freezer still cold",
            "Freezer works, refrigerator section doesn't",
            "Water leaking under the unit or inside",
            "Ice maker not producing, leaking or freezing over",
            "Compressor clicking or short-cycling",
            "Loud buzzing, rattling or fan noise",
            "Frost buildup in the freezer",
            "Door not sealing or gasket torn",
            "Temperature swings and spoiled food",
            "Water dispenser not working",
        ],
    },
    {
        "slug": "washer",
        "name": "Washer",
        "lower": "washer",
        "blurb": "Drain pumps, lid locks, actuators and control boards.",
        "intro": "Washers fail in a handful of predictable places: the drain pump, the lid or door lock, the shift actuator on Whirlpool's Cabrio line, the inlet valve or the control board. We run the machine through a full cycle and repair the part that actually failed — front-load, top-load and high-efficiency models.",
        "symptoms": [
            "Standing water — washer won't drain",
            "Drum won't spin or clothes come out soaked",
            "Leaking from the bottom or door",
            "OE, UE, F21 or other error codes",
            "Drum not turning at all",
            "Loud banging or walking during spin",
            "Lid or door lock stuck",
            "Detergent or fabric softener not dispensing",
            "Washer won't start or stops mid-cycle",
            "Musty smell and residue in the drum",
        ],
    },
    {
        "slug": "dryer",
        "name": "Dryer",
        "lower": "dryer",
        "blurb": "Heating elements, thermal fuses, igniters and venting.",
        "intro": "A dryer that turns but doesn't heat is usually a thermal fuse, heating element, igniter or gas valve coil. A dryer that squeals is usually a drum roller or belt. We check the venting too, because a restricted vent overheats the machine and is a real fire risk.",
        "symptoms": [
            "Turns but clothes stay cold — no heat",
            "Takes two or three cycles to dry",
            "Drum turns but there's no air movement",
            "Loud squealing or grinding",
            "Won't start or shuts off mid-cycle",
            "Overheating or clothes too hot",
            "Gas smell — stop using it and call",
            "Door won't stay closed or latch",
            "Timer or control board dead",
            "Vent clogged, long dry times",
        ],
    },
    {
        "slug": "oven-stove",
        "name": "Oven & Stove",
        "lower": "oven",
        "blurb": "Igniters, elements, thermostats and control boards.",
        "intro": "Oven and range failures are usually the igniter, the bake or broil element, the thermostat, the control board or a burner valve. We work on gas and electric ranges, wall ovens and cooktops — including the built-in and pro-style lines many shops decline.",
        "symptoms": [
            "Oven won't heat or heats unevenly",
            "Burner won't light (gas) or heat (electric)",
            "Igniter clicking constantly",
            "Temperature off by 25°F or more",
            "Oven door won't close or lock",
            "Control board or display dead",
            "Convection fan noisy or not running",
            "Self-clean cycle stuck or error",
            "Cooktop element or induction zone dead",
            "Broiler not working",
        ],
    },
    {
        "slug": "dishwasher",
        "name": "Dishwasher",
        "lower": "dishwasher",
        "blurb": "Drain paths, circulation pumps, diverters and modules.",
        "intro": "Most dishwasher calls come down to a clogged drain path, a failed circulation pump, a stuck diverter or a control module. We clear the drain, test the pump and repair the leak at the door or tub — Bosch E15 and E24 codes included.",
        "symptoms": [
            "Standing water — won't drain",
            "Dishes come out dirty or gritty",
            "Not filling with water",
            "Leaking at the door or under the unit",
            "E15 or E24 error code",
            "Won't start or stuck mid-cycle",
            "No heat — dishes stay wet",
            "Door spring or latch broken",
            "Loud grinding or humming",
            "Detergent door not opening",
        ],
    },
    # Copy for these seven lives in content/service_pages.py (SERVICE_CONTENT)
    # and is merged in by service_text(); a service with no entry is skipped by
    # live_services() rather than rendered empty. They get a service page only:
    # no city×service combos, so combos stays False.
    {"slug": "microwave", "name": "Microwave", "lower": "microwave", "combos": False},
    {"slug": "stove", "name": "Stove", "lower": "stove", "combos": False},
    {"slug": "range", "name": "Range", "lower": "range", "combos": False},
    {"slug": "cooktop", "name": "Cooktop", "lower": "cooktop", "combos": False},
    {"slug": "garbage-disposal", "name": "Garbage Disposal", "lower": "garbage disposal", "combos": False},
    {"slug": "ice-maker", "name": "Ice Maker", "lower": "ice maker", "combos": False},
    {"slug": "freezer", "name": "Freezer", "lower": "freezer", "combos": False},
]

BRANDS = [
    {"slug": "samsung", "name": "Samsung"},
    {"slug": "lg", "name": "LG"},
    {"slug": "whirlpool", "name": "Whirlpool"},
    {"slug": "ge", "name": "GE"},
    {"slug": "kitchenaid", "name": "KitchenAid"},
    {"slug": "sub-zero", "name": "Sub-Zero"},
    {"slug": "viking", "name": "Viking"},
    {"slug": "bosch", "name": "Bosch"},
    # Copy for every brand lives in content/brand_pages.py (BRAND_CONTENT) and
    # is merged in by brand_text(); a brand with no entry is skipped by
    # live_brands() rather than rendered empty.
    {"slug": "amana", "name": "Amana"},
    {"slug": "maytag", "name": "Maytag"},
    {"slug": "jennair", "name": "JennAir"},
    {"slug": "hotpoint", "name": "Hotpoint"},
    {"slug": "frigidaire", "name": "Frigidaire"},
    {"slug": "haier", "name": "Haier"},
    {"slug": "electrolux", "name": "Electrolux"},
    {"slug": "speed-queen", "name": "Speed Queen"},
    {"slug": "fisher-paykel", "name": "Fisher & Paykel"},
    {"slug": "wolf", "name": "Wolf"},
    {"slug": "thermador", "name": "Thermador"},
    {"slug": "ge-monogram", "name": "GE Monogram"},
]


def brand_text(b: dict) -> dict:
    """Merged copy for one brand.

    Module prose wins when content/brand_pages.py has an entry; otherwise the
    brand's own inline tagline/intro/issues are used and the module-only
    sections (paragraphs, error codes, extra FAQs) come back empty.
    """
    c = BRAND_CONTENT.get(b["slug"]) or {}
    merged = dict(b)
    for key in ("tagline", "intro", "issues"):
        if c.get(key):
            merged[key] = c[key]
    merged["tagline"] = merged.get("tagline") or ""
    merged["intro"] = merged.get("intro") or ""
    merged["issues"] = merged.get("issues") or []
    merged["paras"] = c.get("paras") or []
    merged["codes"] = c.get("codes") or []
    merged["faq"] = c.get("faq") or []
    return merged


def brand_ready(b: dict) -> bool:
    t = brand_text(b)
    return bool(t["tagline"] and t["intro"] and t["issues"])


_READY_BRANDS = None


def live_brands() -> list:
    """BRANDS entries with copy to render.

    The 12 brands added for the brand-content pass have no inline text: until
    content/brand_pages.py provides it they are skipped (with a warning) so the
    build neither crashes nor emits empty pages that nothing links to.
    """
    global _READY_BRANDS
    if _READY_BRANDS is None:
        _READY_BRANDS = [b for b in BRANDS if brand_ready(b)]
        missing = [b["slug"] for b in BRANDS if b not in _READY_BRANDS]
        if missing:
            print(f"WARNING: no brand copy for {', '.join(missing)} — skipped; "
                  f"content/brand_pages.py is missing or incomplete")
    return _READY_BRANDS


def service_text(s: dict) -> dict:
    """Merged copy for one service.

    Module prose wins when content/service_pages.py has an entry; otherwise the
    service's own inline blurb/intro/symptoms are used and the module-only
    sections (paragraphs, extra FAQs) come back empty.
    """
    c = SERVICE_CONTENT.get(s["slug"]) or {}
    merged = dict(s)
    for key in ("blurb", "intro", "symptoms"):
        if c.get(key):
            merged[key] = c[key]
    merged["blurb"] = merged.get("blurb") or ""
    merged["intro"] = merged.get("intro") or ""
    merged["symptoms"] = merged.get("symptoms") or []
    merged["paras"] = c.get("paras") or []
    merged["faq"] = c.get("faq") or []
    return merged


def service_ready(s: dict) -> bool:
    t = service_text(s)
    return bool(t["blurb"] and t["intro"] and t["symptoms"])


_READY_SERVICES = None


def live_services() -> list:
    """SERVICES entries with copy to render.

    The 7 services added for the service-content pass have no inline text:
    until content/service_pages.py provides it they are skipped (with one
    warning) so the build neither crashes nor emits empty pages that nothing
    links to.
    """
    global _READY_SERVICES
    if _READY_SERVICES is None:
        _READY_SERVICES = [s for s in SERVICES if service_ready(s)]
        missing = [s["slug"] for s in SERVICES if s not in _READY_SERVICES]
        if missing:
            print(f"WARNING: no service copy for {', '.join(missing)} — skipped; "
                  f"content/service_pages.py is missing or incomplete")
    return _READY_SERVICES


def has_service_combos(s: dict) -> bool:
    """Only the original five services have city×service combo pages."""
    return s.get("combos", True)


SERVICE_ICONS = {
    "refrigerator": "refrigerator",
    "washer": "washer",
    "dryer": "dryer",
    "oven-stove": "oven-range",
    "dishwasher": "dishwasher",
    "microwave": "microwave",
    "stove": "oven-range",
    "range": "oven-range",
    "cooktop": "cooktop",
    "garbage-disposal": "garbage-disposal",
    "ice-maker": "ice-maker",
    "freezer": "freezer",
}

ICON_LABELS = {
    "refrigerator": "Refrigerator",
    "freezer": "Freezer",
    "washer": "Washer",
    "dryer": "Dryer",
    "oven-range": "Range",
    "cooktop": "Cooktop",
    "dishwasher": "Dishwasher",
    "microwave": "Microwave",
    "garbage-disposal": "Garbage disposal",
    "ice-maker": "Ice maker",
    "range-hood": "Range hood",
    "coffee-machine": "Coffee machine",
    "toaster": "Toaster",
    "blender": "Blender",
}

# Icons on a brand page mirror the machines its copy already names.
BRAND_ICONS = {
    "samsung": ["refrigerator", "washer", "dryer", "oven-range", "dishwasher"],
    "lg": ["refrigerator", "washer", "dryer", "oven-range", "dishwasher"],
    "whirlpool": ["refrigerator", "washer", "dryer", "oven-range", "dishwasher"],
    "ge": ["refrigerator", "oven-range", "cooktop", "dishwasher", "washer"],
    "kitchenaid": ["dishwasher", "oven-range", "refrigerator"],
    "sub-zero": ["refrigerator", "freezer"],
    "viking": ["oven-range", "cooktop", "range-hood", "refrigerator"],
    "bosch": ["dishwasher", "washer", "dryer", "oven-range", "cooktop"],
    "amana": ["refrigerator", "freezer", "washer", "dryer", "oven-range"],
    "maytag": ["washer", "dryer", "dishwasher", "refrigerator", "oven-range"],
    "jennair": ["refrigerator", "oven-range", "cooktop", "dishwasher", "range-hood"],
    "hotpoint": ["refrigerator", "oven-range", "washer", "dryer", "dishwasher"],
    "frigidaire": ["refrigerator", "freezer", "washer", "dryer", "oven-range"],
    "haier": ["refrigerator", "freezer", "washer", "dryer", "microwave"],
    "electrolux": ["washer", "dryer", "dishwasher", "refrigerator", "oven-range"],
    "speed-queen": ["washer", "dryer"],
    "fisher-paykel": ["dishwasher", "refrigerator", "freezer", "washer", "dryer"],
    "wolf": ["oven-range", "cooktop", "range-hood", "microwave", "refrigerator"],
    "thermador": ["oven-range", "cooktop", "range-hood", "dishwasher", "refrigerator"],
    "ge-monogram": ["refrigerator", "freezer", "oven-range", "cooktop", "dishwasher"],
}

# Same-parent and same-customer cross-links between brand pages. Rendered as a
# chip row; any slug not in BRANDS (or without copy yet) is skipped.
BRAND_RELATED = {
    "whirlpool": ["maytag", "jennair", "amana", "kitchenaid"],
    "maytag": ["whirlpool", "amana", "jennair"],
    "amana": ["whirlpool", "maytag"],
    "jennair": ["kitchenaid", "whirlpool", "thermador"],
    "kitchenaid": ["jennair", "whirlpool", "maytag"],
    "ge": ["ge-monogram", "hotpoint"],
    "ge-monogram": ["ge", "hotpoint", "thermador"],
    "hotpoint": ["ge", "ge-monogram"],
    "sub-zero": ["wolf", "thermador"],
    "wolf": ["sub-zero", "thermador", "viking"],
    "thermador": ["bosch", "wolf", "ge-monogram"],
    "bosch": ["thermador", "kitchenaid"],
    "viking": ["wolf", "sub-zero", "thermador"],
    "electrolux": ["frigidaire"],
    "frigidaire": ["electrolux", "whirlpool"],
    "haier": ["fisher-paykel"],
    "fisher-paykel": ["haier", "bosch"],
    "speed-queen": ["maytag", "whirlpool"],
    "samsung": ["lg"],
    "lg": ["samsung"],
}

# Machines outside the services, shown as a "call and ask" strip.
OTHER_ICONS = ["range-hood", "coffee-machine", "toaster", "blender"]

CITIES = [
    {"slug": "dacula", "name": "Dacula", "county": "Gwinnett", "zips": "30019", "tier": "core",
     "note": "Our home base — if we're not on a call, we're minutes away."},
    {"slug": "lawrenceville", "name": "Lawrenceville", "county": "Gwinnett", "zips": "30043–30046", "tier": "core",
     "note": "The county seat and one of our busiest routes."},
    {"slug": "buford", "name": "Buford", "county": "Gwinnett and Hall", "zips": "30518–30519", "tier": "core",
     "note": "A straight run up I-985 from the shop."},
    {"slug": "suwanee", "name": "Suwanee", "county": "Gwinnett and Forsyth", "zips": "30024", "tier": "route",
     "note": "On our regular north-Gwinnett route."},
    {"slug": "sugar-hill", "name": "Sugar Hill", "county": "Gwinnett", "zips": "30518", "tier": "core",
     "note": "Next door to Buford — easy to fit into the day."},
    {"slug": "snellville", "name": "Snellville", "county": "Gwinnett", "zips": "30078", "tier": "core",
     "note": "A regular stop on the south side of the county."},
    {"slug": "grayson", "name": "Grayson", "county": "Gwinnett", "zips": "30017", "tier": "core",
     "note": "A straight run down US-20 from Dacula."},
    {"slug": "loganville", "name": "Loganville", "county": "Walton and Gwinnett", "zips": "30052", "tier": "route",
     "note": "Covered on the Walton County side of the route."},
    {"slug": "lilburn", "name": "Lilburn", "county": "Gwinnett", "zips": "30047", "tier": "route",
     "note": "Usually a next-morning slot."},
    {"slug": "norcross", "name": "Norcross", "county": "Gwinnett", "zips": "30071, 30092, 30093", "tier": "route",
     "note": "Southwest Gwinnett — we group these calls by day."},
    {"slug": "duluth", "name": "Duluth", "county": "Gwinnett", "zips": "30096–30097", "tier": "route",
     "note": "On the I-85 corridor route."},
    {"slug": "auburn", "name": "Auburn", "county": "Barrow and Gwinnett", "zips": "30011", "tier": "core",
     "note": "Close enough for same-day when the schedule allows."},
    {"slug": "braselton", "name": "Braselton", "county": "Jackson and Gwinnett", "zips": "30517", "tier": "route",
     "note": "Covered from the Dacula side of the county line."},
    {"slug": "hoschton", "name": "Hoschton", "county": "Jackson", "zips": "30548", "tier": "route",
     "note": "A short run up 124 from the shop."},
    {"slug": "winder", "name": "Winder", "county": "Barrow", "zips": "30680", "tier": "route",
     "note": "On the Barrow County route."},
    {"slug": "johns-creek", "name": "Johns Creek", "county": "Fulton", "zips": "30022, 30097", "tier": "route",
     "note": "North Fulton — scheduled with the Duluth and Suwanee runs."},
    {"slug": "alpharetta", "name": "Alpharetta", "county": "Fulton", "zips": "30004, 30005, 30009", "tier": "route",
     "combos": False, "daily_route": False,
     "note": "North Fulton — run with the Johns Creek and Duluth calls."},
    {"slug": "flowery-branch", "name": "Flowery Branch", "county": "Hall", "zips": "30542", "tier": "route",
     "combos": False, "daily_route": True,
     "note": "A straight run up I-985 past Buford."},
    {"slug": "bethlehem", "name": "Bethlehem", "county": "Barrow", "zips": "30620", "tier": "route",
     "combos": False, "daily_route": True,
     "note": "Up GA-316 on the Barrow County run."},
    {"slug": "cumming", "name": "Cumming", "county": "Forsyth", "zips": "30028, 30040, 30041", "tier": "route",
     "combos": False, "daily_route": False,
     "note": "Forsyth County seat — scheduled on the GA-400 run."},
]

# Towns with combos False get one city page only; their service rows and any
# nearby links point at the city page or the service page, never at a combo
# URL that does not exist.
def has_combos(c: dict) -> bool:
    return c.get("combos", True)


def on_daily_route(c: dict) -> bool:
    return c.get("daily_route", True)


def cap_first(text: str) -> str:
    """Uppercase only the first character.

    str.capitalize() lowercases the rest of the string, which turned the city
    name into "duluth" on every route-town page
    ("Most duluth calls land same-day ...").
    """
    return text[:1].upper() + text[1:] if text else text



# How a town that needs pre-scheduling gets onto the calendar (keyed by slug so the note on
# the page matches the note in CITIES).
SCHEDULED_RUN = {
    "alpharetta": "the north-Fulton calls",
    "cumming": "the GA-400 calls",
}


NEARBY = {
    "dacula": ["lawrenceville", "auburn", "grayson"],
    "lawrenceville": ["dacula", "snellville", "duluth"],
    "buford": ["sugar-hill", "dacula", "flowery-branch"],
    "suwanee": ["duluth", "sugar-hill", "cumming"],
    "sugar-hill": ["buford", "suwanee", "dacula"],
    "snellville": ["grayson", "lawrenceville", "lilburn"],
    "grayson": ["loganville", "snellville", "dacula"],
    "loganville": ["grayson", "snellville", "auburn"],
    "lilburn": ["snellville", "norcross", "lawrenceville"],
    "norcross": ["duluth", "lilburn", "johns-creek"],
    "duluth": ["suwanee", "norcross", "johns-creek"],
    "auburn": ["dacula", "winder", "bethlehem"],
    "braselton": ["hoschton", "auburn", "winder"],
    "hoschton": ["braselton", "auburn", "winder"],
    "winder": ["auburn", "braselton", "hoschton"],
    "johns-creek": ["duluth", "suwanee", "alpharetta"],
    "alpharetta": ["johns-creek", "duluth", "cumming"],
    "flowery-branch": ["buford", "sugar-hill", "suwanee"],
    "bethlehem": ["auburn", "winder", "dacula"],
    "cumming": ["alpharetta", "suwanee", "johns-creek"],
}

SVC = {s["slug"]: s for s in SERVICES}
BRAND = {b["slug"]: b for b in BRANDS}
CITY = {c["slug"]: c for c in CITIES}

# ---------------------------------------------------------------- templates

def prefix_for(path: str) -> str:
    return "" if "/" not in path else "../" * path.count("/")


def public_path(path: str) -> str:
    """Public URL path for a built file: hubs use their directory form.

    'index.html' -> '' (the site root), 'services/index.html' -> 'services/',
    every other file keeps its path unchanged.
    """
    if path == "index.html":
        return ""
    if path.endswith("/index.html"):
        return path[: -len("index.html")]
    return path


def url(path: str, p: str) -> str:
    if path == "index.html":
        return p if p else "./"
    return p + public_path(path)


def _asset_hash(name: str) -> str:
    """First 10 hex chars of an asset's SHA-256 (empty if the file is missing)."""
    try:
        return hashlib.sha256((ROOT / "assets" / name).read_bytes()).hexdigest()[:10]
    except OSError:
        return ""


# Content hashes of the static assets, computed once per build. Bump the query
# string whenever the file changes so returning visitors skip the stale cache.
ASSET_VERSIONS = {
    "styles.css": _asset_hash("styles.css"),
    "app.js": _asset_hash("app.js"),
    "icons/site-sprite.svg": _asset_hash("icons/site-sprite.svg"),
    "logo.svg": _asset_hash("logo.svg"),
    "logo-light.svg": _asset_hash("logo-light.svg"),
}


def asset(name: str, p: str) -> str:
    """Relative URL for an asset in assets/, versioned by its content hash."""
    return f"{p}assets/{name}?v={ASSET_VERSIONS[name]}"


def phone_link(p: str, cls: str = "btn btn-primary", label: str = None) -> str:
    label = label or f"Call {BUSINESS['phone_display']}"
    return (
        f'<a class="{cls}" href="tel:{BUSINESS["phone_href"]}">'
        f'{phone_icon(p)}<span>{label}</span></a>'
    )


def phone_icon(p: str) -> str:
    return (f'<svg class="ico" width="16" height="16" aria-hidden="true" focusable="false">'
            f'<use href="{asset("icons/site-sprite.svg", p)}#ico-phone"></use></svg>')


def sprite_icon(name: str, p: str, cls: str = "ic", size: int = 24) -> str:
    """Icon from the external sprite (keeps the HTML light: one cached file)."""
    return (
        f'<svg class="{cls}" width="{size}" height="{size}" aria-hidden="true" focusable="false">'
        f'<use href="{asset("icons/site-sprite.svg", p)}#{"icon-" if not name.startswith("ico-") else ""}{name}"></use></svg>'
    )


def icon(name: str, p: str, cls: str = "ic") -> str:
    return sprite_icon(name, p, cls)



def _desc_cut(sentence: str, room: int) -> str:
    """Cut one sentence down to `room` chars on a real clause boundary.

    Only commas, semicolons and dashes count as boundaries: cutting at a bare
    space or at "and" leaves stubs like "Same-day when the route." that read
    worse than dropping the clause altogether.
    """
    if room < 24:
        return ""
    cut = sentence[:room]
    for sep in (", ", "; ", " — "):
        i = cut.rfind(sep)
        if i > room * 0.7:
            cut = cut[:i]
            break
    else:
        return ""
    cut = cut.rstrip(" ,;—-")
    if not cut:
        return ""
    return cut if cut.endswith((".", "!", "?")) else cut + "."


def desc_fit(text: str, limit: int = 158) -> str:
    """Trim a meta description to `limit` characters without slicing mid-word.

    Google rewrites anything much past ~160 chars, so every page gets the same
    treatment: keep whole sentences while they fit, then spend the leftover room
    on the next sentence cut at a clause boundary. Dropping the whole next
    sentence would throw away the price and warranty line that every page ends
    with — this keeps them.
    """
    text = " ".join(text.split())
    if len(text) <= limit:
        return text
    out = ""
    for sentence in re.split(r"(?<=[.!?])\s+", text):
        candidate = (out + " " + sentence).strip() if out else sentence
        if len(candidate) <= limit:
            out = candidate
            continue
        piece = _desc_cut(sentence, limit - (len(out) + 1 if out else 0))
        if piece:
            out = (out + " " + piece).strip() if out else piece
        break
    return out or text[:limit]


def head(path: str, title: str, desc: str, schemas: list, noindex: bool = False) -> str:
    p = prefix_for(path)
    desc = desc_fit(desc)
    robots = '<meta name="robots" content="noindex">\n' if noindex else ""
    canonical = SITE_URL + "/" + public_path(path)
    ld = json.dumps({"@context": "https://schema.org", "@graph": schemas}, ensure_ascii=False)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
{robots}<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="EZ FIX Appliance Repair">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{canonical}">
<meta name="theme-color" content="#15171b">
<link rel="icon" href="{p}assets/favicon.svg" type="image/svg+xml">
<meta property="og:image" content="{SITE_URL}/assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="{asset('styles.css', p)}">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


def header(p: str, active: str = "") -> str:
    def cls(key):
        return ' class="is-active"' if active == key else ""

    return f"""<div class="utility">
  <div class="wrap utility-inner">
    <span>Dacula, GA &middot; Gwinnett County</span>
    <span class="utility-hours">{BUSINESS["hours"]}</span>
    <a href="tel:{BUSINESS["phone_href"]}">{BUSINESS["phone_display"]}</a>
  </div>
</div>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="logo" href="{url('index.html', p)}" aria-label="EZ FIX Appliance Repair — home">
      <img class="logo-img" src="{asset('logo.svg', p)}" width="60" height="60" alt="">
    </a>
    <nav class="site-nav" id="site-nav" aria-label="Primary">
      <a href="{url('services/index.html', p)}"{cls('services')}>Services</a>
      <a href="{url('brands/index.html', p)}"{cls('brands')}>Brands</a>
      <a href="{url('areas/index.html', p)}"{cls('areas')}>Service Areas</a>
      <a href="{url('index.html', p)}#pricing">Pricing</a>
      <a href="{url('contact.html', p)}"{cls('contact')}>Contact</a>
    </nav>
    <div class="header-actions">
      <a class="header-phone" href="tel:{BUSINESS["phone_href"]}">{phone_icon(p)}<span>{BUSINESS["phone_display"]}</span></a>
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
    </div>
  </div>
</header>
<main id="main">
"""


def footer(p: str) -> str:
    services = "".join(
        f'<li><a class="footer-repair" href="{url("services/" + s["slug"] + "-repair.html", p)}">'
        f'{icon(SERVICE_ICONS[s["slug"]], p, "ic ic-footer")}<span>{E(s["name"])} repair</span></a></li>'
        for s in live_services()
    )
    areas = "".join(
        f'<li><a href="{url("areas/" + c["slug"] + "-ga.html", p)}">{E(c["name"])}, GA</a></li>'
        for c in CITIES[:8]
    )
    return f"""</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div class="footer-brand">
        <a class="logo logo-light" href="{url('index.html', p)}" aria-label="EZ FIX Appliance Repair — home">
          <img class="logo-img" src="{asset('logo-light.svg', p)}" width="96" height="96" alt="">
        </a>
        <p>Appliance repair for Dacula, Lawrenceville, Buford and the rest of Gwinnett County. Refrigerators, laundry, cooking, dishwashers, microwaves and disposals.</p>
      </div>
      <div>
        <h3>Repairs</h3>
        <ul>{services}</ul>
      </div>
      <div>
        <h3>Service areas</h3>
        <ul>{areas}<li><a href="{url('areas/index.html', p)}">All areas &rarr;</a></li></ul>
      </div>
      <div>
        <h3>Contact</h3>
        <a class="footer-phone" href="tel:{BUSINESS["phone_href"]}">{BUSINESS["phone_display"]}</a>
        <p class="footer-meta">{BUSINESS["hours"]}<br>Dacula, GA {BUSINESS["zip"]}<br><a href="mailto:{BUSINESS["email"]}">{BUSINESS["email"]}</a></p>
        <a class="footer-cta" href="{url('contact.html', p)}">Request a service call &rarr;</a>
      </div>
    </div>
    <div class="footer-bottom">
      <span>&copy; 2026 {BUSINESS["legal"]} &middot; Dacula, GA</span>
      <span>Licensed &amp; insured &middot; 90-day parts and labor warranty</span>
    </div>
  </div>
</footer>
<div class="mobile-call">
  <a class="mc-call" href="tel:{BUSINESS["phone_href"]}">{phone_icon(p)}<span>{BUSINESS["phone_display"]}</span></a>
  <a class="mc-book" href="{url('contact.html', p)}">Request a visit</a>
</div>
<script src="{asset('app.js', p)}" defer></script>
</body>
</html>
"""


def local_business_schema() -> dict:
    return {
        "@type": "LocalBusiness",
        "@id": SITE_URL + "/#business",
        "name": BUSINESS["name"],
        "legalName": BUSINESS["legal"],
        "url": SITE_URL + "/",
        "telephone": "+1-404-918-7021",
        "email": BUSINESS["email"],
        "priceRange": "$$",
        "address": {
            "@type": "PostalAddress",
            "addressLocality": BUSINESS["city"],
            "addressRegion": BUSINESS["state"],
            "postalCode": BUSINESS["zip"],
            "addressCountry": "US",
        },
        "areaServed": [{"@type": "City", "name": f"{c['name']}, GA"} for c in CITIES],
        "openingHoursSpecification": {
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
            "opens": "08:00",
            "closes": "19:00",
        },
        "description": "Appliance repair in Dacula, GA and across Gwinnett County: refrigerators, freezers, washers, dryers, ovens, stoves, ranges, cooktops, dishwashers, microwaves, ice makers and garbage disposals.",
        "sameAs": ["https://maps.google.com/?cid=15711213794097606959"],
    }


def breadcrumb_schema(crumbs: list, path: str) -> dict:
    items = []
    for i, (label, target) in enumerate(crumbs, start=1):
        if target is None:
            target = path
        items.append({
            "@type": "ListItem",
            "position": i,
            "name": label,
            "item": SITE_URL + "/" + public_path(target),
        })
    return {"@type": "BreadcrumbList", "itemListElement": items}


def faq_schema(faqs: list) -> dict:
    return {
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
            for q, a in faqs
        ],
    }


def page(path: str, title: str, desc: str, body: str, faqs: list = None,
         crumbs: list = None, active: str = "", extra_schemas: list = None,
         noindex: bool = False) -> str:
    p = prefix_for(path)
    schemas = [local_business_schema()]
    if crumbs:
        schemas.append(breadcrumb_schema(crumbs, path))
    if faqs:
        schemas.append(faq_schema(faqs))
    if extra_schemas:
        schemas.extend(extra_schemas)
    return head(path, title, desc, schemas, noindex=noindex) + header(p, active) + body + footer(p)


def write(path: str, content: str, priority: str = "0.6") -> None:
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")
    PAGES.append((path, priority))


PAGES = []

# ---------------------------------------------------------------- components

def crumbs_html(items: list, p: str) -> str:
    parts = []
    for label, target in items:
        if target:
            parts.append(f'<a href="{url(target, p)}">{E(label)}</a>')
        else:
            parts.append(f'<span aria-current="page">{E(label)}</span>')
    return '<nav class="breadcrumb" aria-label="Breadcrumb">' + '<span class="sep">/</span>'.join(parts) + "</nav>"


def county_label(c: dict) -> str:
    parts = c["county"].split(" and ")
    if len(parts) > 1:
        return " & ".join(parts) + " counties"
    return c["county"] + " County"


def oxford(items: list) -> str:
    """'a, b and c' — the list style the site copy uses elsewhere."""
    items = list(items)
    if len(items) <= 2:
        return " and ".join(items)
    return ", ".join(items[:-1]) + " and " + items[-1]


def county_names() -> list:
    """Unique counties in CITIES order, splitting 'Gwinnett and Hall' entries."""
    names = []
    for c in CITIES:
        for part in c["county"].split(" and "):
            if part not in names:
                names.append(part)
    return names


def page_hero(eyebrow: str, h1: str, lede: str, chips: list = None,
              crumbs: list = None, p: str = "", aside: str = "",
              icon_name: str = "", icons: list = None) -> str:
    chip_html = ""
    if chips:
        chip_html = '<ul class="chip-row">' + "".join(f"<li>{E(c)}</li>" for c in chips) + "</ul>"
    icon_html = ""
    if icon_name:
        icon_html = f'<span class="hero-icon">{icon(icon_name, p)}</span>'
    icons_html = ""
    if icons:
        icons_html = '<ul class="icon-row">' + "".join(
            f'<li>{icon(i, p)}<span>{E(ICON_LABELS[i])}</span></li>' for i in icons
        ) + "</ul>"
    crumb_html = crumbs_html(crumbs, p) if crumbs else ""
    if aside:
        inner = f"""<div class="page-hero-grid">
      <div>{crumb_html}{icon_html}<span class="eyebrow">{E(eyebrow)}</span><h1>{h1}</h1><p class="lede">{lede}</p>{icons_html}{chip_html}</div>
      {aside}
    </div>"""
    else:
        inner = f"""{crumb_html}{icon_html}<span class="eyebrow">{E(eyebrow)}</span>
      <h1>{h1}</h1>
      <p class="lede">{lede}</p>
      {icons_html}
      {chip_html}"""
    return f'<section class="page-hero"><div class="wrap">{inner}</div></section>'


def price_card(p: str, compact: bool = False) -> str:
    return f"""<div class="price-card">
  <span class="price-label">Diagnostic visit</span>
  <p class="price"><span class="currency">$</span>{BUSINESS["fee"]}</p>
  <p class="price-sub">Credited toward the repair when you approve it.</p>
  <ul class="tick-list">
    <li>Travel to your address</li>
    <li>Full diagnosis in front of you</li>
    <li>Written estimate before any work</li>
  </ul>
  <p class="price-foot">Decline the repair and the ${BUSINESS["fee"]} diagnostic is all you owe.</p>
  {"" if compact else phone_link(p, "btn btn-dark btn-block")}
</div>"""


def booking_form(p: str) -> str:
    service_opts = "".join(f'<option value="{s["slug"]}">{E(s["name"])}</option>' for s in live_services())
    brand_opts = "".join(f'<option value="{b["slug"]}">{E(b["name"])}</option>' for b in live_brands())
    return f"""<form class="call-form" method="post" action="https://ezfixpro.net/send.php" data-lead-form novalidate>
  <div class="hp" aria-hidden="true">
    <label>Company<input name="website" type="text" tabindex="-1" autocomplete="off"></label>
  </div>
  <input type="hidden" name="page" value="{E(p or 'index.html')}">
  <div class="field-row">
    <label>Name<input name="name" type="text" autocomplete="name" required></label>
    <label>Phone<input name="phone" type="tel" inputmode="tel" autocomplete="tel" required></label>
  </div>
  <div class="field-row">
    <label>ZIP code<input name="zip" type="text" inputmode="numeric" autocomplete="postal-code" maxlength="5" required></label>
    <label>Appliance<select name="appliance" required>
      <option value="">Choose&hellip;</option>{service_opts}
    </select></label>
  </div>
  <label>Brand<select name="brand">
    <option value="">Not sure</option>{brand_opts}<option value="other">Other</option>
  </select></label>
  <label>What's happening?<textarea name="symptom" rows="2" placeholder="e.g. fridge is warm, freezer still cold"></textarea></label>
  <button class="btn btn-primary btn-block" type="submit">Request callback</button>
  <p class="form-status" role="status" aria-live="polite"></p>
</form>"""


def dispatch_card(p: str) -> str:
    return f"""<aside class="dispatch">
  <h2>Request a service call</h2>
  <p class="dispatch-sub">Same-day slots go fast. Call for the fastest response — the form is for callbacks.</p>
  {booking_form(p)}
  <p class="dispatch-alt">Or call <a href="tel:{BUSINESS["phone_href"]}">{BUSINESS["phone_display"]}</a> &middot; {BUSINESS["hours"]}</p>
</aside>"""


def service_card(s: dict, p: str, featured: bool = False, index: int = 1) -> str:
    t = service_text(s)
    syms = "".join(f"<li>{E(x)}</li>" for x in t["symptoms"][:3])
    return f"""<a class="service-card{' is-featured' if featured else ''}" href="{url('services/' + s['slug'] + '-repair.html', p)}">
  <span class="card-icon">{icon(SERVICE_ICONS[s["slug"]], p, "ic ic-card")}</span>
  <span class="card-index">{index:02d}</span>
  <h3>{E(s["name"])} repair</h3>
  <p class="card-note">{E(t["blurb"])}</p>
  <ul class="card-symptoms">{syms}</ul>
  <span class="card-link">{E(s["name"])} repair &rarr;</span>
</a>"""


def symptom_list(items: list, limit: int = None) -> str:
    use = items[:limit] if limit else items
    return '<ul class="symptom-list">' + "".join(f"<li>{E(x)}</li>" for x in use) + "</ul>"


def brand_chips(p: str, exclude: str = "") -> str:
    items = []
    for b in live_brands():
        if b["slug"] == exclude:
            continue
        items.append(f'<li><a class="chip" href="{url("brands/" + b["slug"] + "-repair.html", p)}">{E(b["name"])}</a></li>')
    return '<ul class="chip-row chip-row-links">' + "".join(items) + "</ul>"


def area_links(p: str, exclude: str = "", limit: int = None) -> str:
    cities = [c for c in CITIES if c["slug"] != exclude]
    if limit:
        cities = cities[:limit]
    items = "".join(
        f'<li><a href="{url("areas/" + c["slug"] + "-ga.html", p)}"><span>{E(c["name"])}</span><small>{E(c["zips"])}</small></a></li>'
        for c in cities
    )
    return f'<ul class="area-list">{items}</ul>'


def process_block(p: str, heading: str = "How a service call runs") -> str:
    return f"""<section class="section section-tight">
  <div class="wrap">
    <div class="section-head">
      <div><span class="eyebrow">The visit</span><h2>{E(heading)}</h2></div>
      <p class="lede">No call center, no vague window. One technician, a written estimate, and a repair you can watch happen.</p>
    </div>
    <ol class="steps">
      <li><span class="step-num">01</span><h3>Call or send the form</h3><p>Tell us the appliance, the brand and what it's doing. We'll give you an arrival window and call before heading over.</p></li>
      <li><span class="step-num">02</span><h3>Diagnose and quote</h3><p>The technician tests the machine in front of you, names the failed part, and prices parts and labor before starting.</p></li>
      <li><span class="step-num">03</span><h3>Repair and warranty</h3><p>Most repairs finish on the first visit. You keep the failed part and get a {BUSINESS["warranty"]} warranty on parts and labor.</p></li>
    </ol>
  </div>
</section>"""


def faq_block(faqs: list, p: str, eyebrow: str = "FAQ", heading: str = "Straight answers",
              intro: str = "") -> str:
    items = "".join(
        f'<details><summary>{E(q)}</summary><div class="faq-a"><p>{E(a)}</p></div></details>'
        for q, a in faqs
    )
    if not intro:
        intro = f"Can't find your answer? Call {BUSINESS['phone_display']} — a person answers during business hours."
    return f"""<section class="section">
  <div class="wrap faq-grid">
    <div class="faq-intro">
      <span class="eyebrow">{E(eyebrow)}</span>
      <h2>{E(heading)}</h2>
      <p>{intro}</p>
      {phone_link(p, "btn btn-ghost")}
    </div>
    <div class="faq-list">{items}</div>
  </div>
</section>"""


def warranty_band() -> str:
    return f"""<section class="dark-band">
  <div class="wrap band-grid">
    <div>
      <span class="eyebrow eyebrow-light">Warranty &amp; paperwork</span>
      <h2>The part is warranted. The price is agreed first.</h2>
    </div>
    <ul class="band-list">
      <li><strong>{BUSINESS["warranty"]} warranty</strong><span>Parts and labor on the repair we performed, from the invoice date. The terms are printed on the invoice.</span></li>
      <li><strong>Licensed &amp; insured</strong><span>Work performed by the owner-operated EZ FIX crew, with liability coverage on every visit.</span></li>
      <li><strong>You keep the failed part</strong><span>Ask for it. Seeing the burned board or cracked pump is worth more than a paragraph of reassurance.</span></li>
    </ul>
  </div>
</section>"""


def star_icon(p: str) -> str:
    return (f'<svg class="review-star" aria-hidden="true" focusable="false">'
            f'<use href="{asset("icons/site-sprite.svg", p)}#ico-star"></use></svg>')


def chevron(p: str, direction: str) -> str:
    return (f'<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" '
            f'focusable="false"><use href="{asset("icons/site-sprite.svg", p)}'
            f'#ico-chevron-{direction}"></use></svg>')


def review_stars(p: str) -> str:
    return (
        '<span class="review-stars" role="img" aria-label="5 out of 5 stars">'
        + star_icon(p) * 5
        + "</span>"
    )


def reviews_block(p: str) -> str:
    """Horizontal review slider. Server-rendered cards; the arrows are a
    progressive enhancement over native sideways scrolling, so nothing depends
    on JS to be readable. Only ever placed on the homepage."""
    if not REVIEWS:
        return ""
    cards = "".join(
        f"""      <li class="review-card">
        {review_stars(p)}
        <blockquote>&ldquo;{E(text)}&rdquo;</blockquote>
        <footer class="review-foot">
          <span class="review-name">{E(name)}</span>
          <span class="review-meta">Google review &middot; {E(when)} &middot; {E(job)}</span>
        </footer>
      </li>
"""
        for name, text, when, job in REVIEWS
    )
    return f"""<section class="section section-alt" id="reviews" data-carousel>
  <div class="wrap">
    <div class="section-head review-head">
      <div><span class="eyebrow">Reviews</span><h2>{E(RATING)} out of 5 from {COUNT} Google reviews.</h2></div>
      <div class="review-head-side">
        <p class="lede">Excerpts from our Google Business Profile, newest first.
          <a href="{E(PROFILE_URL)}" target="_blank" rel="noopener">Read all {COUNT} on Google &rarr;</a></p>
        <div class="review-nav">
          <button type="button" class="review-btn" data-prev aria-label="Previous reviews">{chevron(p, "left")}</button>
          <p class="review-status" data-status>1&ndash;3 of {len(REVIEWS)}</p>
          <button type="button" class="review-btn" data-next aria-label="Next reviews">{chevron(p, "right")}</button>
        </div>
      </div>
    </div>
    <div class="review-carousel">
      <ul class="review-track" data-track tabindex="0" aria-label="Customer reviews — swipe, drag or use the arrow buttons">
{cards}      </ul>
    </div>
  </div>
</section>"""


def cta_band(p: str, heading: str = "Something's not working. Let's fix it today.",
             sub: str = "Call for a same-day slot, or send the form and we'll call you back.") -> str:
    return f"""<section class="cta-band">
  <div class="wrap cta-inner">
    <div>
      <span class="eyebrow">Dacula, GA &middot; {BUSINESS["hours"]}</span>
      <h2>{E(heading)}</h2>
      <p>{E(sub)}</p>
    </div>
    <div class="cta-actions">
      {phone_link(p, "btn btn-dark")}
      <a class="btn btn-ghost-dark" href="{url('contact.html', p)}">Request a visit</a>
    </div>
  </div>
</section>"""


# ---------------------------------------------------------------- FAQs

_BRAND_NAMES = [b["name"] for b in live_brands()]

HOME_FAQ = [
    ("How much does a service call cost?",
     f"${BUSINESS['fee']} for the diagnostic visit. It covers travel, a full diagnosis and a written estimate. When you approve the repair, the ${BUSINESS['fee']} comes off the bill; if you decline, the ${BUSINESS['fee']} is all you owe."),
    ("Can you come today?",
     "Often, yes. Same-day slots depend on the route and whether the part is on the van — call before noon for the best chance. A refrigerator that's completely warm gets priority because food safety doesn't wait."),
    ("Do you repair or replace?",
     "We'll tell you when a repair stops making sense: when parts and labor approach half the price of a comparable new unit, or when an older refrigerator needs sealed-system work. You get the number and the reasoning, then you decide."),
    ("Which brands do you service?",
     f"{len(_BRAND_NAMES)} brands have their own page here — {oxford(_BRAND_NAMES[:8])} among them — plus Miele and Kenmore for the older machines. If yours isn't listed, call and ask; the answer is usually yes."),
    ("What does the 90-day warranty cover?",
     "Parts and labor on the repair we performed, for 90 days from the invoice date. It doesn't cover an unrelated failure elsewhere in the machine. The terms are printed on your invoice."),
    ("Do you carry parts on the van?",
     "Common failures — drain pumps, igniters, lid locks, heating elements, thermostats — usually ride on the van. A specialty or factory part can take a few days; we'll tell you the lead time before you approve the repair."),
]


def service_faqs(s: dict) -> list:
    return [
        (f"How much is {s['lower']} repair?",
         f"The diagnostic is ${BUSINESS['fee']} and is credited toward the repair when you approve it. The repair price depends on the failed part; you get a written estimate before any work starts."),
        ("Can you fix it on the first visit?",
         f"Most {s['lower']} repairs finish on the first visit because the common parts ride on the van. If a factory part has to be ordered, we schedule the return visit before we leave."),
        ("Is the work warranted?",
         f"Yes — 90 days on parts and labor for the repair we performed, from the invoice date."),
        (f"Do you work on built-in and premium {s['lower']} units?",
         "Yes. We service standard and premium lines, including the built-in units many shops decline."),
    ]


def brand_kit(b: dict, n: int = 3) -> str:
    """The machines a brand is known for here, lowercase and list-ready."""
    labels = [ICON_LABELS[i].lower() for i in BRAND_ICONS.get(b["slug"], ["refrigerator", "washer", "dryer"])]
    return oxford(labels[:n])


def brand_faqs(b: dict) -> list:
    """The three questions every brand page answers.

    Kept short and spoken: the answers are the shared half of these pages, so
    every extra boilerplate sentence raises the duplication across all 20 at
    once (and the brand's own machines, drawn from BRAND_ICONS, are what makes
    each answer different).
    """
    kit = brand_kit(b)
    return [
        (f"Do you use OEM parts for {b['name']}?",
         "OEM where the part matters and is available; a quality equivalent where it doesn't change reliability. The estimate names the part."),
        (f"How fast can you get {b['name']} parts?",
         f"Common {kit} parts ride on the van; factory-only parts take a few business days, quoted before you approve."),
        (f"Is {b['name']} repair worth it?",
         "Usually, under about eight years old with a pump, board or igniter fault. Older sealed-system units are where replacement can win — we'll compare."),
    ]


CITY_FAQ_TEMPLATE = [
    ("How much does a service call cost in {city}?",
     "$65–75 for the diagnostic visit, and the fee is credited toward the repair when you approve it."),
    ("Can you come to {city} today?",
     "Often. {tier_line} Call before noon for the best chance and we'll tell you honestly what's open."),
    ("Which appliances do you repair in {city}?",
     "Refrigerators, washers, dryers, ovens and stoves, and dishwashers — gas and electric, standard and built-in. If you're not sure your appliance is covered, call and describe it."),
]


def city_faqs(c: dict) -> list:
    if not on_daily_route(c):
        run = SCHEDULED_RUN.get(c["slug"], "the day's north run")
        tier_line = (f"{c['name']} is booked onto {run}, so the window is confirmed on the phone "
                     f"rather than promised same-day.")
    elif c["tier"] == "core":
        tier_line = f"{c['name']} is one of the towns we reach first, so same-day is realistic when the part is on the van."
    else:
        tier_line = f"{c['name']} is on our regular route, so most calls there land same-day or the next morning."
    return [(q.format(city=c["name"]),
             a.format(city=c["name"], tier_line=tier_line))
            for q, a in CITY_FAQ_TEMPLATE]


COMBO_FAQ_TEMPLATE = [
    ("How much does {service} repair cost in {city}?",
     f"The ${BUSINESS['fee']} diagnostic covers the visit and is credited toward the repair when you approve it. The repair itself is priced from the failed part — in writing, before work starts."),
    ("Can you get to {city} today?",
     "Same-day depends on the route and the part. Call before noon and we'll give you a real window for the visit, not a whole-day promise."),
    ("What if the repair isn't worth it?",
     "We'll say so. If parts and labor approach half the price of a comparable new unit, or the machine needs sealed-system work at an age where that doesn't pay back, you'll hear it before you spend."),
]


def services_hub_faqs() -> list:
    return [
        ("Which appliances does EZ FIX repair?",
         "All 12 categories listed on this page: refrigerators, freezers, washers, dryers, ovens, stoves, ranges, cooktops, dishwashers, microwaves, ice makers and garbage disposals — gas and electric, standard and built-in."),
        ("Do you repair both gas and electric appliances?",
         f"Yes — gas and electric ranges, ovens, dryers and cooktops are all on the route, and the diagnostic is ${BUSINESS['fee']} whichever fuel type you have. Tell us the fuel type when you call so we send the right parts."),
        ("How does the diagnostic work?",
         f"The diagnostic visit is ${BUSINESS['fee']}. It covers travel, testing the machine on site and a written estimate before any work starts. Approve the repair and the fee is credited toward the bill; decline it and that fee is all you owe. The work carries a {BUSINESS['warranty']} parts and labor warranty."),
    ]


def areas_hub_faqs() -> list:
    return [
        ("Do you cover my town?",
         f"If it's one of the {len(CITIES)} towns listed on this page, yes — across {oxford(county_names())} counties. If your town isn't on the list, call and we'll tell you straight whether it's on the route."),
        ("Does the diagnostic cost more for a town further out?",
         f"The diagnostic is ${BUSINESS['fee']} and covers the drive; it's credited toward the repair when you approve it. The visit window and the drive are confirmed on the phone before we book."),
        ("How is the arrival window set?",
         "The route decides it: towns on the daily loop usually get same-day or next morning, while towns on a scheduled run like Alpharetta or Cumming are booked onto that run and the window is confirmed on the phone before we head out."),
    ]


def brands_hub_faqs() -> list:
    n = len(live_brands())
    return [
        ("Where do I find the model number?",
         "On the sticker inside the refrigerator door, behind the washer's lid, or on the dryer door frame. A photo of the rating plate helps us confirm the exact part before the visit."),
        ("Do you service built-in and pro-style brands?",
         "Yes — Sub-Zero, Wolf, Thermador, Viking, JennAir and GE Monogram each have a page here, alongside the major US brands. Built-in units many shops decline are part of the regular work."),
        ("What if my brand isn't listed?",
         f"{n} brands have their own page here, and Miele and Kenmore are also serviced. If yours isn't listed, call with the make and model and we'll tell you straight whether it's a job we take."),
    ]


def contact_faqs() -> list:
    return [
        ("What should I have ready when I call?",
         "The appliance type and brand, the model number if you can find it, what it's doing — noise, leak, error code, no heat — and your ZIP code and best callback number."),
        ("What are your hours?",
         f"{BUSINESS['hours']}. Call for the fastest response during those hours; the form is for callbacks, and email is slower than the phone."),
        ("What happens after I send the form?",
         f"We call back with an arrival window and confirm it on the phone before the technician heads out. The ${BUSINESS['fee']} diagnostic covers travel, testing on site and a written estimate; approve the repair and the fee is credited toward the bill."),
    ]


# ---------------------------------------------------------------- Gwinnett County

def gwinnett_cities() -> list:
    """CITIES entries that sit (wholly or partly) in Gwinnett County."""
    return [c for c in CITIES if "Gwinnett" in c["county"]]


# Used only until content/local_pages.py exists: keeps the county hub publishing
# instead of failing the build. Replaced wholesale once the module provides
# GWINNETT.
GWINNETT_FALLBACK = {
    "lede": (f"EZ FIX repairs refrigerators, washers, dryers, ovens, stoves and dishwashers across Gwinnett "
             f"County, from the Dacula shop out to Lawrenceville, Buford, Suwanee, Duluth and Norcross. "
             f"One technician, a written estimate, and a ${BUSINESS['fee']} diagnostic that comes off the repair."),
    "sections": [
        ("Our home county",
         [f"Dacula is where the van starts, which makes Gwinnett the county we know best — the county seat at "
          f"Lawrenceville, the I-85 corridor through Duluth and Norcross, and the older neighborhoods around "
          f"Lilburn and Snellville as much as the new builds north of Buford.",
          f"Every town inside the Gwinnett line is on the same rate, so the "
          f"diagnostic costs the same whether you're two minutes away or on the far side of the county."]),
        ("What we repair here",
         ["The appliances that stop a household: refrigerators, washers, dryers, ovens and stoves, dishwashers, "
          "microwaves, freezers, ice makers and garbage disposals — gas and electric, standard and built-in. "
          "Parts for the common failures ride on the van, "
          "and factory parts are sourced with the lead time quoted before you approve the work."]),
    ],
    "faq": [
        ("How much does a service call cost in Gwinnett County?",
         f"${BUSINESS['fee']} for the diagnostic visit anywhere in the county, credited toward the repair when you approve it."),
        ("Which Gwinnett towns do you cover?",
         ", ".join(c["name"] for c in gwinnett_cities()) + "."),
        ("Can you come out the same day?",
         "Often. Gwinnett is our home county, so same-day is realistic when the part is on the van. Call before noon for the best chance."),
    ],
}


def gwinnett_content() -> dict:
    return GWINNETT or GWINNETT_FALLBACK


def county_service_schema(cities: list) -> dict:
    """Service schema for the county hub: its own @id, provider points at the
    LocalBusiness node — never a second copy of the business @id."""
    return {
        "@type": "Service",
        "@id": SITE_URL + "/areas/gwinnett-county-ga.html#service",
        "name": "Appliance repair in Gwinnett County, GA",
        "serviceType": "Appliance repair",
        "provider": {"@id": SITE_URL + "/#business"},
        "areaServed": [{"@type": "City", "name": f"{c['name']}, GA"} for c in cities],
        "description": ("Refrigerator, washer, dryer, oven, stove, dishwasher, microwave and freezer repair in "
                        + ", ".join(c["name"] for c in cities) + ", GA."),
    }


def service_page_schema(s: dict, path: str, area_cities: list, area_label: str) -> dict:
    """Service schema for a service page or a city×service combo page: its own
    @id, provider pointing at the LocalBusiness node."""
    return {
        "@type": "Service",
        "@id": SITE_URL + "/" + public_path(path) + "#service",
        "name": f"{s['name']} repair in {area_label}, GA",
        "serviceType": f"{s['name']} repair",
        "provider": {"@id": SITE_URL + "/#business"},
        "areaServed": [{"@type": "City", "name": f"{c['name']}, GA"} for c in area_cities],
        "description": service_text(s)["blurb"],
    }


# ---------------------------------------------------------------- pages

def home_page() -> None:
    p = ""
    faqs = HOME_FAQ
    service_cards = "".join(
        service_card(s, p, featured=(i == 0), index=i + 1) for i, s in enumerate(live_services())
    )
    body = f"""<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <span class="eyebrow">Dacula, GA &middot; Gwinnett County</span>
      <h1>Appliance repair in Gwinnett — <em>usually the same day.</em></h1>
      <p class="lede">Refrigerators, washers, dryers, ovens, stoves, cooktops, dishwashers, microwaves, freezers, ice makers and garbage disposals. One technician diagnoses the fault, quotes the repair before starting, and backs the work for 90 days.</p>
      <div class="hero-actions">
        {phone_link(p, "btn btn-primary btn-lg")}
        <a class="btn btn-ghost" href="#services">See what we fix</a>
      </div>
      <a class="hero-rating" href="#reviews">{review_stars(p)}<span>{E(RATING)} from {COUNT} Google reviews</span></a>
      <ul class="trust-row">
        <li>Same-day &amp; next-day visits</li>
        <li>${BUSINESS["fee"]} diagnostic, credited to the repair</li>
        <li>Licensed &amp; insured</li>
      </ul>
    </div>
    {dispatch_card(p)}
  </div>
</section>

{reviews_block(p)}

<section class="section" id="services">
  <div class="wrap">
    <div class="section-head">
      <div><span class="eyebrow">What we repair</span><h2>The appliances that stop a household</h2></div>
      <p class="lede">Each job starts from the symptom you're seeing — not a generic tune-up. Pick the machine, or call and describe the noise.</p>
    </div>
    <div class="service-grid">{service_cards}</div>
  </div>
</section>

<section class="section section-alt" id="pricing">
  <div class="wrap split">
    <div class="prose">
      <span class="eyebrow">Pricing</span>
      <h2>The price is settled before the repair starts.</h2>
      <p>The ${BUSINESS["fee"]} diagnostic covers the visit: travel, a full diagnosis, and a written estimate before any work begins.</p>
      <p>Approve the repair and the diagnostic fee comes off the bill. Decline it and ${BUSINESS["fee"]} is all you owe — no surprise labor line, no charge for the estimate.</p>
      <ul class="tick-list tick-list-lg">
        <li>Travel to your address</li>
        <li>Diagnosis in front of you, not over the phone</li>
        <li>Written estimate — parts and labor, itemized</li>
        <li>You keep the failed part</li>
      </ul>
    </div>
    {price_card(p)}
  </div>
</section>

{process_block(p)}

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <div><span class="eyebrow">Brands</span><h2>We know the brands in your kitchen.</h2></div>
      <p class="lede">The brand pages list the failures we see most on each line — and where the parts come from.</p>
    </div>
    <ul class="brand-grid">
      {"".join(f'<li><a href="{url("brands/" + b["slug"] + "-repair.html", p)}"><span>{E(b["name"])}</span><small>Repair &rarr;</small></a></li>' for b in live_brands())}
    </ul>
    <p class="brand-note">Also serviced: Miele and Kenmore. <a href="{url('contact.html', p)}">Ask about yours &rarr;</a></p>
  </div>
</section>

<section class="section section-alt" id="areas">
  <div class="wrap split">
    <div class="prose">
      <span class="eyebrow">Service area</span>
      <h2>Based in Dacula. On the road across Gwinnett.</h2>
      <p>We run Lawrenceville, Buford, Snellville, Duluth, Winder and the towns between them, with no trip charge added to the diagnostic.</p>
      <p>If your town isn't listed, call. We'll tell you straight whether we cover it and when we can be there.</p>
      <a class="btn btn-ghost" href="{url('areas/index.html', p)}">All service areas</a>
    </div>
    <div>{area_links(p, limit=12)}
      <a class="area-more" href="{url('areas/index.html', p)}">See all {len(CITIES)} areas &rarr;</a>
    </div>
  </div>
</section>

{warranty_band()}

{faq_block(faqs, p)}

{cta_band(p)}
"""
    desc = ("Same-day appliance repair in Dacula, GA and across Gwinnett County. Refrigerators, washers, dryers, "
            f"ovens, dishwashers, microwaves and more. ${BUSINESS['fee']} diagnostic, 90-day warranty.")
    write("index.html", page(
        "index.html",
        "Appliance Repair in Dacula, GA | Same-Day Service | EZ FIX",
        desc, body, faqs=faqs, crumbs=[("Home", None)], active="home"
    ), "1.0")


def services_hub() -> None:
    path = "services/index.html"
    p = prefix_for(path)
    services = live_services()
    cards = ""
    for i, s in enumerate(services):
        t = service_text(s)
        cards += f"""<a class="hub-card" href="{url('services/' + s['slug'] + '-repair.html', p)}">
  <span class="card-icon">{icon(SERVICE_ICONS[s["slug"]], p, "ic ic-card")}</span>
  <span class="card-index">{i+1:02d}</span>
  <h2>{E(s['name'])} repair</h2>
  <p>{E(t['blurb'])}</p>
  <ul class="card-symptoms">{"".join(f"<li>{E(x)}</li>" for x in t["symptoms"][:4])}</ul>
  <span class="card-link">View {E(s['lower'])} repair &rarr;</span>
</a>"""
    other_items = "".join(
        f'<li>{icon(i, p, "ic ic-wall")}<span>{E(ICON_LABELS[i])}</span></li>' for i in OTHER_ICONS
    ) + f"""<li class="wall-cta"><span>Not on the list?</span><a href="tel:{BUSINESS["phone_href"]}">Call {BUSINESS["phone_display"]}</a></li>"""
    faqs = services_hub_faqs()
    body = page_hero(
        "Services", "Appliance repair services",
        f"{len(services)} appliance categories, each with the symptoms we're called for most, the brands we service and the price before work starts.",
        chips=["Same-day when the route allows", f"${BUSINESS['fee']} diagnostic — credited to the repair", "90-day parts & labor warranty"],
        crumbs=[("Home", "index.html"), ("Services", None)],
        p=p,
    ) + f"""<section class="section"><div class="wrap">
  <div class="hub-grid">{cards}</div>
</div></section>
<section class="section section-alt"><div class="wrap">
  <div class="section-head">
    <div><span class="eyebrow">Small appliances</span><h2>If it plugs in, ask.</h2></div>
    <p class="lede">Range hoods, coffee machines, toasters and blenders are the questions we get most. Not every model is a job we take — call with the make and we'll tell you straight before you book.</p>
  </div>
  <ul class="appliance-wall">{other_items}</ul>
</div></section>
{faq_block(faqs, p)}
{cta_band(p)}"""
    write("services/index.html", page(
        "services/index.html",
        f"Appliance Repair Services | {len(services)} Appliance Types | EZ FIX",
        f"Appliance repair services in Dacula, GA: refrigerator, washer, dryer, oven and stove, dishwasher, microwave, freezer and more. ${BUSINESS['fee']} diagnostic, 90-day warranty.",
        body, faqs=faqs, crumbs=[("Home", "index.html"), ("Services", None)], active="services"
    ), "0.8")


def service_page(s: dict) -> None:
    t = service_text(s)
    path = f"services/{s['slug']}-repair.html"
    p = prefix_for(path)

    # Module FAQs first, then the generic ones — same question never twice.
    faqs, seen = [], set()
    for q, a in list(t["faq"]) + service_faqs(t):
        key = q.strip().lower()
        if key in seen:
            continue
        seen.add(key)
        faqs.append((q, a))

    combos = has_service_combos(s)
    city_links = "".join(
        f'<li><a href="{url((s["slug"] + "-repair-" + c["slug"] + "-ga.html") if combos and has_combos(c) else "areas/" + c["slug"] + "-ga.html", p)}">{E(c["name"])}</a></li>'
        for c in CITIES
    )
    paras_html = ""
    if t["paras"]:
        paras = "".join(f"<p>{E(x)}</p>" for x in t["paras"])
        paras_html = f'<h2>What goes wrong and how we trace it</h2>\n    {paras}'
    city_intro = (
        "We cover every town below — on a regular route from Dacula or by appointment. Each page lists the same symptoms with local scheduling notes."
        if combos else
        "We cover every town below — on a regular route from Dacula or by appointment. Each link opens the town page with the appliances we repair there, the ZIPs we cover and the local scheduling notes."
    )
    h1_area = "Gwinnett County" if combos else "Dacula"
    body = page_hero(
        "Service",
        f"{E(s['name'])} repair in {h1_area}, GA",
        f"{E(t['blurb'])} Diagnosed on site, quoted in writing, and repaired with a {BUSINESS['warranty']} warranty on parts and labor.",
        chips=["Same-day when the route allows", f"${BUSINESS['fee']} diagnostic — credited to the repair", "Licensed & insured"],
        crumbs=[("Home", "index.html"), ("Services", "services/index.html"), (f"{s['name']} repair", None)],
        aside=dispatch_card(p),
        icon_name=SERVICE_ICONS[s["slug"]],
        p=p,
    ) + f"""
<section class="section"><div class="wrap page-grid">
  <div class="prose">
    <h2>What we actually fix</h2>
    <p>{E(t['intro'])}</p>
    {paras_html}
    <h2>Common {E(s['lower'])} problems we're called for</h2>
    {symptom_list(t['symptoms'])}
    <h2>Brands we service</h2>
    <p>We stock or source parts for the major US brands. Brand pages list the specific failures we see most.</p>
    {brand_chips(p)}
    <h2>{E(s['name'])} repair by city</h2>
    <p>{city_intro}</p>
    <ul class="city-inline">{city_links}</ul>
  </div>
  <aside class="aside">
    {price_card(p)}
    <div class="aside-card">
      <h3>Book a {E(s['lower'])} call</h3>
      <p>Tell us the brand and what it's doing. We'll give you an arrival window and call before heading over.</p>
      {phone_link(p, "btn btn-dark btn-block")}
      <a class="aside-link" href="{url('contact.html', p)}">Or request a callback &rarr;</a>
    </div>
  </aside>
</div></section>
{process_block(p)}
{faq_block(faqs, p)}
{cta_band(p, f"{s['name']} acting up? Let's get it diagnosed.")}
"""
    write(path, page(
        path,
        f"{s['name']} Repair in Dacula, GA | EZ FIX Appliance Repair",
        f"{s['name']} repair in Dacula, GA and across Gwinnett County. {t['blurb']} ${BUSINESS['fee']} diagnostic, 90-day warranty. Same-day when the route allows.",
        body,
        faqs=faqs,
        crumbs=[("Home", "index.html"), ("Services", "services/index.html"), (f"{s['name']} repair", None)],
        active="services",
        extra_schemas=[service_page_schema(s, path, CITIES, h1_area)],
    ), "0.8")


def brands_hub() -> None:
    path = "brands/index.html"
    p = prefix_for(path)
    brands = live_brands()
    cards = ""
    for i, b in enumerate(brands):
        t = brand_text(b)
        cards += f"""<a class="hub-card" href="{url('brands/' + b['slug'] + '-repair.html', p)}">
  <span class="card-index">{i+1:02d}</span>
  <h2>{E(b['name'])} repair</h2>
  <p>{E(t['tagline'])}</p>
  <ul class="card-symptoms">{"".join(f"<li>{E(x)}</li>" for x in t["issues"][:3])}</ul>
  <span class="card-link">{E(b['name'])} repair &rarr;</span>
</a>"""
    faqs = brands_hub_faqs()
    body = page_hero(
        "Brands", "Appliance brands we repair",
        "American homeowners search repair by brand — so each brand has its own page listing the failures we see most and how parts are sourced.",
        chips=["OEM where it matters", "Factory parts sourced", "Built-in & pro-style lines"],
        crumbs=[("Home", "index.html"), ("Brands", None)],
        p=p,
    ) + f"""<section class="section"><div class="wrap">
  <div class="hub-grid hub-grid-4">{cards}</div>
  <p class="brand-note">Also serviced: Miele and Kenmore. <a href="{url('contact.html', p)}">Ask about yours &rarr;</a></p>
</div></section>
{faq_block(faqs, p)}
{cta_band(p)}"""
    # Title and description derive from BRANDS so the list cannot go stale.
    lead = [b["name"] for b in brands[:6]]
    rest = len(brands) - len(lead)
    write("brands/index.html", page(
        "brands/index.html",
        f"Appliance Brands We Repair | {len(brands)} Brands | EZ FIX",
        f"Brand appliance repair in Dacula, GA: {', '.join(lead)} and {rest} more. "
        f"${BUSINESS['fee']} diagnostic, 90-day warranty.",
        body, faqs=faqs, crumbs=[("Home", "index.html"), ("Brands", None)], active="brands"
    ), "0.8")


def brand_page(b: dict) -> None:
    t = brand_text(b)
    path = f"brands/{b['slug']}-repair.html"
    p = prefix_for(path)

    # Module FAQs first, then the generic ones — same question never twice.
    faqs, seen = [], set()
    for q, a in list(t["faq"]) + brand_faqs(t):
        key = q.strip().lower()
        if key in seen:
            continue
        seen.add(key)
        faqs.append((q, a))

    service_links = "".join(
        f'<li><a href="{url("services/" + s["slug"] + "-repair.html", p)}">{E(s["name"])} repair</a></li>'
        for s in live_services()
    )

    fails_html = ""
    if t["paras"]:
        paras = "".join(f"<p>{E(x)}</p>" for x in t["paras"])
        fails_html = f'<h2>What fails first on {E(b["name"])}</h2>\n    {paras}'

    codes_html = ""
    if t["codes"]:
        rows = "".join(
            f"<li><strong>{E(pair[0])}</strong> — {E(pair[1])}</li>"
            for pair in t["codes"] if len(pair) >= 2
        )
        if rows:
            codes_html = ('<h2>Error codes we see</h2>\n'
                          f'    <p>What the display is telling you on your {E(b["name"])}:</p>\n'
                          f'    <ul class="tick-list">{rows}</ul>')

    ready = {x["slug"]: x for x in live_brands()}
    related = [s for s in BRAND_RELATED.get(b["slug"], []) if s in ready]
    related_html = ""
    if related:
        chips = "".join(
            f'<li><a class="chip" href="{url("brands/" + s + "-repair.html", p)}">{E(ready[s]["name"])}</a></li>'
            for s in related
        )
        related_html = ('<h2>Related brands we also repair</h2>\n'
                        f'    <ul class="chip-row chip-row-links">{chips}</ul>')

    body = page_hero(
        "Brand service",
        f"{E(b['name'])} appliance repair in Dacula, GA",
        E(t["tagline"]),
        chips=["Same-day when the route allows", f"${BUSINESS['fee']} diagnostic — credited to the repair", "90-day parts & labor warranty"],
        crumbs=[("Home", "index.html"), ("Brands", "brands/index.html"), (f"{b['name']} repair", None)],
        aside=dispatch_card(p),
        icons=BRAND_ICONS.get(b["slug"], ["refrigerator", "washer", "dryer", "oven-range"]),
        p=p,
    ) + f"""
<section class="section"><div class="wrap page-grid">
  <div class="prose">
    <h2>Working on {E(b['name'])} appliances</h2>
    <p>{E(t['intro'])}</p>
    <h2>Common {E(b['name'])} failures we're called for</h2>
    {symptom_list(t['issues'])}
    {fails_html}
    {codes_html}
    <h2>What we repair</h2>
    <ul class="city-inline">{service_links}</ul>
    <h2>Parts and lead time</h2>
    <p>Common {E(b['name'])} wear parts — pumps, elements, igniters, lid locks, boards — ride on the van or come from a local supplier.</p>
    <h2>Where we service {E(b['name'])}</h2>
    <p>All {len(CITIES)} towns on our route, from Dacula out to {oxford([E(x['name']) for x in CITIES[-3:]])}.</p>
    <p><a class="btn btn-ghost" href="{url('areas/index.html', p)}">Check your area</a></p>
    {related_html}
  </div>
  <aside class="aside">
    {price_card(p)}
    <div class="aside-card">
      <h3>{E(b['name'])} not behaving?</h3>
      <p>Model number, brand and symptom — we'll tell you what the call looks like.</p>
      {phone_link(p, "btn btn-dark btn-block")}
      <a class="aside-link" href="{url('contact.html', p)}">Request a callback &rarr;</a>
    </div>
  </aside>
</div></section>
{faq_block(faqs, p, intro=E(f"The {b['name']} questions we get on the phone, answered."))}
{cta_band(p, f"{b['name']} repair, without the guesswork.")}
"""
    write(path, page(
        path,
        f"{b['name']} Appliance Repair in Dacula, GA | EZ FIX",
        # Built from the machine list, not the tagline: a long tagline gets cut
        # by desc_fit mid-clause and pushes the price and warranty off the end.
        f"{b['name']} appliance repair in Dacula, GA and Gwinnett County — "
        f"{brand_kit(b, 3)}. ${BUSINESS['fee']} diagnostic, 90-day warranty.",
        body,
        faqs=faqs,
        crumbs=[("Home", "index.html"), ("Brands", "brands/index.html"), (f"{b['name']} repair", None)],
        active="brands",
    ), "0.8")


def county_page() -> None:
    """Gwinnett County hub — the county-level page the Gwinnett city pages and
    combos link up to."""
    path = "areas/gwinnett-county-ga.html"
    p = prefix_for(path)
    gw = gwinnett_cities()
    content = gwinnett_content()
    faqs = content.get("faq") or GWINNETT_FALLBACK["faq"]

    section_html = ""
    for i, (heading, paras) in enumerate(content.get("sections") or []):
        alt = " section-alt" if i % 2 else ""
        section_html += f"""
<section class="section{alt}"><div class="wrap prose county-copy">
  <h2>{E(heading)}</h2>
  {"".join(f"<p>{E(x)}</p>" for x in paras)}
</div></section>"""

    city_rows = "".join(
        f"""<a class="area-row" href="{url('areas/' + c['slug'] + '-ga.html', p)}">
  <span class="area-name">{E(c['name'])}</span>
  <span class="area-county">{E(county_label(c))}</span>
  <span class="area-zip">{E(c['zips'])}</span>
  <span class="area-arrow">&rarr;</span>
</a>"""
        for c in gw
    )
    svc_links = "".join(
        f'<li><a href="{url("services/" + s["slug"] + "-repair.html", p)}">{E(s["name"])} repair</a></li>'
        for s in live_services()
    )
    body = page_hero(
        "Service area",
        "Appliance repair in Gwinnett County, GA",
        E(content["lede"]),
        chips=[f"{len(gw)} Gwinnett towns", f"${BUSINESS['fee']} diagnostic — credited to the repair",
               "90-day parts & labor warranty"],
        crumbs=[("Home", "index.html"), ("Service areas", "areas/index.html"), ("Gwinnett County", None)],
        aside=dispatch_card(p),
        p=p,
    ) + section_html + f"""
<section class="section"><div class="wrap">
  <div class="section-head">
    <div><span class="eyebrow">Cities</span><h2>Gwinnett towns on the route</h2></div>
    <p class="lede">Each town has its own page with the appliances we repair there, the ZIPs we cover and the local scheduling notes. A few of these towns straddle the county line — the row says so.</p>
  </div>
  <div class="area-table">{city_rows}</div>
  <p class="brand-note">Town not on the list? <a href="{url('areas/index.html', p)}">See every service area &rarr;</a></p>
</div></section>

<section class="section section-alt"><div class="wrap split">
  <div class="prose">
    <span class="eyebrow">What we repair</span>
    <h2>Every appliance we repair, one county</h2>
    <p>Refrigerators, washers, dryers, ovens, stoves, cooktops, dishwashers, microwaves, freezers, ice makers and garbage disposals — gas and electric, standard and built-in. Each service page lists the symptoms we're called for most and the price before work starts.</p>
    <ul class="city-inline">{svc_links}</ul>
    <h2>Brands we service in Gwinnett</h2>
    <p>Parts for the major US brands ride on the van or come from a local supplier. Brand pages list the specific failures we see most.</p>
    {brand_chips(p)}
  </div>
  <div class="aside-card aside-card-light">
    <h3>Book a Gwinnett call</h3>
    <p>Tell us the town, the appliance and the symptom. We'll call back with a window.</p>
    {phone_link(p, "btn btn-dark btn-block")}
    <a class="aside-link" href="{url('contact.html', p)}">Request a callback &rarr;</a>
  </div>
</div></section>

{faq_block(faqs, p, heading="Gwinnett County: the short answers")}
{cta_band(p, "Appliance down in Gwinnett County? Call EZ FIX.")}
"""
    write(path, page(
        path,
        "Appliance Repair in Gwinnett County, GA | EZ FIX",
        ("Appliance repair across Gwinnett County, GA — refrigerators, washers, dryers, ovens, stoves, "
         f"dishwashers, microwaves and freezers in {len(gw)} towns including Lawrenceville, Buford, Suwanee, Duluth and Norcross. "
         f"${BUSINESS['fee']} diagnostic, 90-day warranty."),
        body,
        faqs=faqs,
        crumbs=[("Home", "index.html"), ("Service areas", "areas/index.html"), ("Gwinnett County", None)],
        active="areas",
        extra_schemas=[county_service_schema(gw)],
    ), "0.8")


def areas_hub() -> None:
    path = "areas/index.html"
    p = prefix_for(path)
    rows = "".join(
        f"""<a class="area-row" href="{url('areas/' + c['slug'] + '-ga.html', p)}">
  <span class="area-name">{E(c['name'])}, GA</span>
  <span class="area-county">{E(county_label(c))}</span>
  <span class="area-zip">{E(c['zips'])}</span>
  <span class="area-arrow">&rarr;</span>
</a>"""
        for c in CITIES
    )
    n_towns = len(CITIES)
    hub_lede = (f"{n_towns} towns across {oxford(county_names())}. Same-day when the route "
                f"allows, the diagnostic covers the drive, and the window is confirmed on the phone.")
    hub_desc = (f"Appliance repair in {', '.join(c['name'] for c in CITIES[:5])} and "
                f"{n_towns - 5} more towns across {oxford(county_names())}, GA.")
    faqs = areas_hub_faqs()
    body = page_hero(
        "Service area", "Appliance repair across Gwinnett and beyond",
        hub_lede,
        chips=["Same-day & next-day routes", f"${BUSINESS['fee']} diagnostic — credited to the repair", "Licensed & insured"],
        crumbs=[("Home", "index.html"), ("Service areas", None)],
        p=p,
    ) + f"""<section class="section"><div class="wrap">
  <a class="hub-card county-card" href="{url('areas/gwinnett-county-ga.html', p)}">
    <span class="eyebrow">County guide</span>
    <h2>Gwinnett County appliance repair</h2>
    <p>One page for the whole county: the {len(gwinnett_cities())} Gwinnett towns we cover, their ZIPs, and a link to each town's repair page.</p>
    <span class="card-link">Gwinnett County repair guide &rarr;</span>
  </a>
  <div class="area-table">{rows}</div>
  <p class="brand-note">Town not on the list? Call anyway — we'll tell you straight whether the drive makes sense.</p>
</div></section>
{faq_block(faqs, p)}
{cta_band(p)}"""
    write("areas/index.html", page(
        "areas/index.html",
        "Service Areas | Appliance Repair in Gwinnett County, GA | EZ FIX",
        hub_desc,
        body, faqs=faqs, crumbs=[("Home", "index.html"), ("Service areas", None)], active="areas"
    ), "0.8")


def city_page(c: dict) -> None:
    path = f"areas/{c['slug']}-ga.html"
    p = prefix_for(path)
    faqs = city_faqs(c)
    content = CITY_CONTENT.get(c["slug"]) or {}
    intro = (content.get("intro") or "").strip()
    county_link = (
        f'<a href="{url("areas/gwinnett-county-ga.html", p)}">Gwinnett County guide</a>'
        if "Gwinnett" in c["county"] else
        f'<a href="{url("areas/index.html", p)}">full service-area list</a>'
    )
    local_block = ""
    if content.get("paras"):
        paras_html = "".join(f"<p>{E(x)}</p>" for x in content["paras"][:3])
        hoods = content.get("neighborhoods") or []
        marks = content.get("landmarks") or []
        drive = (content.get("drive") or "").strip()
        hood_html = ""
        if hoods:
            hood_html = ('<div class="aside-card"><h3>Neighborhoods we cover</h3><ul class="place-list">'
                         + "".join(f"<li>{E(x)}</li>" for x in hoods) + "</ul></div>")
        mark_html = ""
        if marks:
            mark_html = ('<div class="aside-card"><h3>Landmarks nearby</h3><ul class="place-list">'
                         + "".join(f"<li>{E(x)}</li>" for x in marks) + "</ul></div>")
        drive_html = f"<p>{E(drive)}.</p>" if drive else ""
        aside_html = f'<aside class="aside">{hood_html}{mark_html}</aside>' if (hood_html or mark_html) else ""
        local_block = f"""
<section class="section"><div class="wrap split">
  <div class="prose">
    <span class="eyebrow">Local knowledge</span>
    <h2>{E(c['name'])}, GA: the local picture</h2>
    {paras_html}
    {drive_html}
    <p>Coming from outside {E(c['name'])}? The {county_link} covers the towns around it.</p>
  </div>
  {aside_html}
</div></section>"""
    svc_rows = ""
    for s in live_services():
        t = service_text(s)
        combo = has_service_combos(s) and has_combos(c)
        href = (f"{s['slug']}-repair-{c['slug']}-ga.html" if combo
                else f"services/{s['slug']}-repair.html")
        svc_rows += f"""<a class="svc-row" href="{url(href, p)}">
  <span>{E(s['name'])} repair</span><span class="z">{E(t['blurb'])}</span><span class="area-arrow">&rarr;</span>
</a>"""
    nearby = "".join(
        f'<li><a href="{url("areas/" + CITY[n]["slug"] + "-ga.html", p)}">{E(CITY[n]["name"])}, GA</a></li>'
        for n in NEARBY[c["slug"]]
    )
    if not on_daily_route(c):
        run = SCHEDULED_RUN.get(c["slug"], "the day's north run")
        tier_line = f"most {c['name']} visits are booked onto {run} and confirmed by phone"
    elif c["tier"] == "core":
        tier_line = f"same-day is realistic in {c['name']} when the part is on the van"
    else:
        tier_line = f"most {c['name']} calls land same-day or the next morning"
    if on_daily_route(c):
        route_p = (f"{E(c['name'])} sits in {E(county_label(c))}, on our regular run from Dacula — "
                   f"the diagnostic covers the drive and the window is confirmed when you call.")
        hero_tail = "and the diagnostic covers the trip."
    else:
        run = SCHEDULED_RUN.get(c["slug"], "the day's north run")
        route_p = (f"{E(c['name'])} runs on {run} rather than the daily Gwinnett loop — we schedule it "
                   f"that way and confirm the window on the phone before the technician heads out.")
        hero_tail = "and the window is confirmed when you call."
    same_day_p = ("Same-day slots depend on the route and the part. Call before noon and we'll tell you "
                  "honestly whether we can make it today, or book the next morning and hold the window."
                  if on_daily_route(c) else
                  f"Route days for {E(c['name'])} are set ahead, so calling early in the week gets a "
                  f"tighter window than calling the same morning. The drive and the estimate are "
                  f"confirmed before we book.")
    local_lede = (f"Every appliance below has its own page with the symptoms, brands and pricing for {E(c['name'])}. If the machine isn't listed, call and describe it."
                  if has_combos(c) else
                  f"Each service below has its own page with the symptoms, brands and pricing. {E(c['name'])} runs on the same visit and the same estimate. If the machine isn't listed, call and describe it.")
    body = page_hero(
        "Service area",
        f"Appliance repair in {E(c['name'])}, GA",
        E(intro) if intro else
        f"{E(c['note'])} {cap_first(tier_line)}. Diagnostic ${BUSINESS['fee']}, credited to the repair, {hero_tail}",
        chips=[f"ZIP {E(c['zips'])}", f"${BUSINESS['fee']} diagnostic — credited to the repair", "90-day parts & labor warranty"],
        crumbs=[("Home", "index.html"), ("Service areas", "areas/index.html"), (f"{c['name']}, GA", None)],
        aside=dispatch_card(p),
        p=p,
    ) + local_block + f"""
<section class="section"><div class="wrap">
  <div class="section-head">
    <div><span class="eyebrow">Local repairs</span><h2>What we fix in {E(c['name'])}</h2></div>
    <p class="lede">{local_lede}</p>
  </div>
  <div class="svc-table">{svc_rows}</div>
</div></section>

<section class="section section-alt"><div class="wrap split">
  <div class="prose">
    <span class="eyebrow">Why us</span>
    <h2>{E(c['name'])} is on the route, not an exception.</h2>
    <p>{E(c['note'])} {cap_first(tier_line)}.</p>
    <p>{route_p}</p>
    <p>{same_day_p}</p>
    <ul class="tick-list tick-list-lg">
      <li>One technician, start to finish</li>
      <li>Written estimate before any work</li>
      <li>Common parts on the van</li>
      <li>{BUSINESS['warranty']} warranty on parts and labor</li>
    </ul>
  </div>
  {price_card(p)}
</div></section>

<section class="section"><div class="wrap">
  <div class="section-head">
    <div><span class="eyebrow">Symptoms</span><h2>What {E(c['name'])} calls us about</h2></div>
    <p class="lede">These are the failures that fill the schedule — if yours sounds like one of them, say so when you call.</p>
  </div>
  {symptom_list([
      "Refrigerator warm, freezer still cold",
      "Washer full of standing water",
      "Dryer turns but clothes stay cold",
      "Oven won't heat or heats unevenly",
      "Dishwasher won't drain",
      "Ice maker leaking or not producing",
      "Washer banging during spin",
      "Oven igniter clicking constantly",
  ])}
</div></section>

{process_block(p)}

<section class="section section-alt"><div class="wrap split">
  <div class="prose">
    <span class="eyebrow">Nearby</span>
    <h2>Other towns we cover near {E(c['name'])}</h2>
    <p>If you're just outside {E(c['name'])}, one of these pages is probably closer to your address.</p>
    <ul class="nearby-list">{nearby}</ul>
    <a class="btn btn-ghost" href="{url('areas/index.html', p)}">All service areas</a>
  </div>
  <div class="aside-card aside-card-light">
    <h3>Book a visit in {E(c['name'])}</h3>
    <p>Tell us the appliance, brand and symptom. We'll call back with a window.</p>
    {phone_link(p, "btn btn-dark btn-block")}
    <a class="aside-link" href="{url('contact.html', p)}">Request a callback &rarr;</a>
  </div>
</div></section>

{faq_block(faqs, p)}
{cta_band(p, f"Appliance down in {E(c['name'])}? Call EZ FIX.")}
"""
    write(path, page(
        path,
        f"Appliance Repair in {c['name']}, GA | EZ FIX",
        f"Appliance repair in {c['name']}, GA ({c['zips']}). Refrigerators, washers, dryers, ovens, dishwashers, microwaves and more. ${BUSINESS['fee']} diagnostic, 90-day warranty. Same-day when the route allows.",
        body,
        faqs=faqs,
        crumbs=[("Home", "index.html"), ("Service areas", "areas/index.html"), (f"{c['name']}, GA", None)],
        active="areas",
    ), "0.7")


def combo_page(s: dict, c: dict) -> None:
    p = ""
    path = f"{s['slug']}-repair-{c['slug']}-ga.html"
    st = service_text(s)
    faqs = [(q.format(service=s["lower"], city=c["name"]), a.format(service=s["lower"], city=c["name"])) for q, a in COMBO_FAQ_TEMPLATE]
    content = CITY_CONTENT.get(c["slug"]) or {}
    area_href = url("areas/" + c["slug"] + "-ga.html", p)
    county_href = url("areas/gwinnett-county-ga.html", p)
    areas_href = url("areas/index.html", p)
    city_section = ""
    if content.get("paras"):
        city_paras = "".join(f"<p>{E(x)}</p>" for x in content["paras"])
        hoods = content.get("neighborhoods") or []
        marks = content.get("landmarks") or []
        drive = (content.get("drive") or "").strip()
        place_bits = []
        if hoods:
            place_bits.append(f"we cover {E(', '.join(hoods))}")
        if marks:
            place_bits.append(f"and we're a short drive from {E(', '.join(marks))}")
        place_html = f"<p>In {E(c['name'])} proper, {' '.join(place_bits)}.</p>" if place_bits else ""
        drive_html = f"<p>{E(drive)}.</p>" if drive else ""
        county_tail = (f', or the <a href="{county_href}">Gwinnett County guide</a>'
                       if "Gwinnett" in c["county"] else f', or <a href="{areas_href}">every service area</a>')
        city_section = f"""
<section class="section section-alt"><div class="wrap prose county-copy">
  <span class="eyebrow">{E(c['name'])}</span>
  <h2>{E(s['name'])} calls around {E(c['name'])}</h2>
  {city_paras}
  {place_html}
  {drive_html}
  <p>More on the town, and the other appliances we repair there: <a href="{area_href}">{E(c['name'])} appliance repair</a>{county_tail}.</p>
</div></section>"""
    def _nearby_li(n: str) -> str:
        nc = CITY[n]
        if has_combos(nc):
            return (f'<li><a href="{url(f"{s["slug"]}-repair-{nc["slug"]}-ga.html", p)}">'
                    f'{E(s["name"])} repair in {E(nc["name"])}</a></li>')
        return (f'<li><a href="{url("areas/" + nc["slug"] + "-ga.html", p)}">'
                f'{E(nc["name"])}, GA</a></li>')
    nearby = "".join(_nearby_li(n) for n in NEARBY[c["slug"]])
    other_svcs = "".join(
        f'<a class="svc-row" href="{url(f"{o["slug"]}-repair-{c["slug"]}-ga.html", p)}"><span>{E(o["name"])} repair</span><span class="area-arrow">&rarr;</span></a>'
        for o in live_services() if o["slug"] != s["slug"] and has_service_combos(o)
    )
    tier_line = (f"Most {c['name']} visits get same-day slots when you call before noon."
                 if c["tier"] == "core" else
                 f"We run {c['name']} on the regular route — most calls land same-day or the next morning.")
    body = page_hero(
        f"{c['name']}, GA",
        f"{E(s['name'])} repair in {E(c['name'])}, GA",
        f"{E(st['blurb'])} {tier_line} Diagnostic ${BUSINESS['fee']}, credited toward the repair when you approve it.",
        chips=[f"ZIP {E(c['zips'])}", "Same-day when the route allows", "90-day parts & labor warranty"],
        crumbs=[("Home", "index.html"), ("Service areas", "areas/index.html"),
                (f"{c['name']}, GA", f"areas/{c['slug']}-ga.html"), (f"{s['name']} repair", None)],
        aside=dispatch_card(p),
    ) + f"""
<section class="section"><div class="wrap page-grid">
  <div class="prose">
    <h2>{E(s['name'])} repair for {E(c['name'])} households</h2>
    <p>A {E(s['lower'])} that fails in {E(c['name'])} fails the same way it does anywhere else — the difference is how fast someone can get to it. {E(c['name'])} is on our run from Dacula, and the diagnostic covers the trip.</p>
    <p>{E(st['intro'])}</p>
    <h2>Symptoms we fix in {E(c['name'])}</h2>
    {symptom_list(st['symptoms'], limit=8)}
    <h2>Brands we service in {E(c['name'])}</h2>
    <p>Parts for the major US brands ride on the van or come from a local supplier. Brand pages list the specific failures we see most.</p>
    {brand_chips(p)}
    <h2>What the visit costs</h2>
    <p>The ${BUSINESS['fee']} diagnostic covers travel, a full diagnosis and a written estimate. Approve the repair and the fee is credited; decline it and the ${BUSINESS['fee']} is all you owe.</p>
    <h2>Other repairs in {E(c['name'])}</h2>
    <div class="svc-table svc-table-compact">{other_svcs}</div>
  </div>
  <aside class="aside">
    {price_card(p)}
    <div class="aside-card">
      <h3>{E(s['name'])} down in {E(c['name'])}?</h3>
      <p>{BUSINESS['hours']}. Call for the fastest response — the form is for callbacks.</p>
      {phone_link(p, "btn btn-dark btn-block")}
      <a class="aside-link" href="{url('contact.html', p)}">Request a callback &rarr;</a>
    </div>
  </aside>
</div></section>

{city_section}

{process_block(p)}

<section class="section section-alt"><div class="wrap split">
  <div class="prose">
    <span class="eyebrow">Nearby</span>
    <h2>{E(s['name'])} repair near {E(c['name'])}</h2>
    <p>Same service, same pricing, one town over.</p>
    <ul class="nearby-list">{nearby}</ul>
  </div>
  <div>
    <div class="aside-card aside-card-light">
      <h3>Not sure it's worth repairing?</h3>
      <p>We'll compare the repair against a comparable new unit and tell you which way the numbers point — before you spend.</p>
      <a class="aside-link" href="{url('index.html', p)}#pricing">How pricing works &rarr;</a>
    </div>
  </div>
</div></section>

{faq_block(faqs, p, heading=f"{s['name']} repair in {c['name']}: the short answers")}
{cta_band(p, f"{s['name']} repair in {c['name']} — call EZ FIX.")}
"""
    write(path, page(
        path,
        f"{s['name']} Repair in {c['name']}, GA | EZ FIX",
        f"{s['name']} repair in {c['name']}, GA. {s['blurb']} ${BUSINESS['fee']} diagnostic credited to the repair, 90-day warranty, same-day when the route allows.",
        body,
        faqs=faqs,
        crumbs=[("Home", "index.html"), ("Service areas", "areas/index.html"),
                (f"{c['name']}, GA", f"areas/{c['slug']}-ga.html"), (f"{s['name']} repair", None)],
        active="areas",
        extra_schemas=[service_page_schema(s, path, [c], c["name"])],
    ), "0.6")


def contact_page() -> None:
    p = ""
    faqs = contact_faqs()
    body = page_hero(
        "Contact",
        "Book a service call",
        f"Call {BUSINESS['phone_display']} for the fastest response, or send the form and we'll call back with a window. {BUSINESS['hours']}.",
        chips=["Licensed & insured", f"${BUSINESS['fee']} diagnostic — credited to the repair", "90-day parts & labor warranty"],
        crumbs=[("Home", "index.html"), ("Contact", None)],
    ) + f"""
<section class="section"><div class="wrap page-grid">
  <div class="prose">
    <h2>Have this ready when you call</h2>
    <p>The model number is on a sticker inside the refrigerator door, behind the washer's lid, or on the dryer door frame. A photo of the rating plate saves a trip.</p>
    <ul class="tick-list tick-list-lg">
      <li>Appliance type and brand</li>
      <li>Model number if you can find it</li>
      <li>What it's doing — noise, leak, error code, no heat</li>
      <li>Your ZIP code and the best callback number</li>
    </ul>
    <h2>What happens next</h2>
    <p>We give you an arrival window, call before heading over, and diagnose in front of you. You get a written price before any work starts. Approve it and the ${BUSINESS['fee']} diagnostic is credited to the repair.</p>
    <h2>Service area</h2>
    <p>{oxford([E(c['name']) for c in CITIES])} — from Dacula outward, by route or by appointment.</p>
    <p><a href="{url('areas/index.html', p)}">See all service areas &rarr;</a></p>
    <h2>Email</h2>
    <p>For photos, model plates or warranty paperwork: <a href="mailto:{BUSINESS['email']}">{BUSINESS['email']}</a>. For scheduling, call — email is slower.</p>
  </div>
  <aside class="aside">
    <div class="aside-card aside-card-dark">
      <h3>Request a callback</h3>
      <p>Same-day slots go fast. This form is for callbacks; the phone is faster.</p>
      {booking_form(p)}
    </div>
    <div class="aside-card">
      <h3>Call directly</h3>
      <a class="big-phone" href="tel:{BUSINESS['phone_href']}">{BUSINESS['phone_display']}</a>
      <p>{BUSINESS['hours']}<br>Dacula, GA {BUSINESS['zip']}</p>
    </div>
  </aside>
</div></section>
{faq_block(faqs, p)}
{cta_band(p)}
"""
    write("contact.html", page(
        "contact.html",
        "Contact | Book Appliance Repair in Dacula, GA | EZ FIX",
        f"Book appliance repair in Dacula, GA. Call {BUSINESS['phone_display']} or request a callback. {BUSINESS['hours']}. ${BUSINESS['fee']} diagnostic, 90-day warranty.",
        body, faqs=faqs, crumbs=[("Home", "index.html"), ("Contact", None)], active="contact"
    ), "0.8")


def not_found() -> None:
    p = ""
    body = page_hero(
        "404", "That page isn't on the route.",
        "The link is broken or the page moved. The appliances are still here — start from the services list or call us.",
        chips=[BUSINESS["phone_display"]],
        crumbs=[("Home", "index.html"), ("Not found", None)],
    ) + f"""<section class="section"><div class="wrap">
  <p><a class="btn btn-primary" href="{url('index.html', p)}">Back to home</a>
  <a class="btn btn-ghost" href="{url('services/index.html', p)}">All services</a></p>
</div></section>"""
    (ROOT / "404.html").write_text(page("404.html", "Page not found | EZ FIX Appliance Repair",
                                        "The link is broken or the page moved. Start from the services "
                                        "list or call EZ FIX appliance repair in Dacula, GA.",
                                        body, noindex=True), encoding="utf-8")


def sitemap() -> None:
    rows = []
    for path, priority in PAGES:
        loc = SITE_URL + "/" + public_path(path)
        rows.append(f"  <url><loc>{loc}</loc><lastmod>{TODAY}</lastmod><priority>{priority}</priority></url>")
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           + "\n".join(rows) + "\n</urlset>\n")
    (ROOT / "sitemap.xml").write_text(xml, encoding="utf-8")
    (ROOT / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n", encoding="utf-8")


def main() -> None:
    PAGES.clear()
    home_page()
    services_hub()
    for s in live_services():
        service_page(s)
    brands_hub()
    for b in live_brands():
        brand_page(b)
    areas_hub()
    county_page()
    for c in CITIES:
        city_page(c)
    for c in CITIES:
        for s in live_services():
            if has_service_combos(s) and has_combos(c):
                combo_page(s, c)
    contact_page()
    not_found()
    sitemap()
    print(f"Built {len(PAGES)} pages + 404 + sitemap")


if __name__ == "__main__":
    main()
