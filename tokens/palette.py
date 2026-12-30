"""The palette, the type scale, the corner radii, the shadows and the overlay icons as rules (tokens v3.10): one
neutral hue, even lightness steps, hover, ink and boundary states as fixed lightness offsets on the
family's hue; and the text styles every surface may use, each a name with a size, line height and
weight. Writes the ``value`` and ``srgb`` of every colour token, the ``type.groups`` styles and the
``radius``, ``shadow`` and ``badge`` groups in tokens/tokens.json from these rules, and reports the contrast of the pairs the guidelines verify. Run from the repository root:

    python3 tokens/palette.py            write tokens.json and print the contrast table
    python3 tokens/palette.py --check    exit 1 if tokens.json differs from the rules, or a pair fails

Contrast is measured two ways: the Design System's (luminance = OKLCH L³, see the guidelines,
"Measuring contrast") and WCAG's own sRGB formula. Both must pass.
"""

import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOKENS = HERE / "tokens.json"

# ---------------------------------------------------------------- the rules
NEUTRAL_HUE = 258.0      # the dark surfaces' hue, the brand's identity surface; every grey sits on it
ACCENT_HUE = 34.6        # the orange
TEAL_HUE = 188.4         # the teal
VIOLET_HUE = 300.0       # the second brand colour (v3.4): strictly confidential, and the first chart series

# (lightness, chroma) per neutral, light and dark theme. Light surfaces step 1.000, 0.980, 0.955;
# dark surfaces 0.160, 0.205, 0.290: even steps within each theme.
NEUTRALS = {
    "bg":              {"light": (1.000, 0.000), "dark": (0.160, 0.010)},
    "surface":         {"light": (0.980, 0.002), "dark": (0.290, 0.014)},
    "surface-alt":     {"light": (0.955, 0.004), "dark": (0.205, 0.012)},
    "text":            {"light": (0.090, 0.014), "dark": (0.967, 0.002)},
    "ink":             {"light": (0.090, 0.014), "dark": (0.090, 0.014)},
    "surface-overlay": {"light": (0.235, 0.013), "dark": (0.235, 0.013)},
    "control-off":     {"light": (0.588, 0.016), "dark": (0.588, 0.016)},
}
# Translucent neutrals: the text (light) or bg (dark) hue with an alpha, as before.
ALPHAS = {
    "line":        {"light": ("text", 0.12), "dark": ("text", 0.12)},
    "line-raised": {"light": ("text", 0.08), "dark": ("text", 0.08)},   # v3.8: under shadow-raised, which draws the edge too
    "text-dim":    {"light": ("text", 0.62), "dark": ("text", 0.66)},
    "text-dimmer": {"light": ("text", 0.55), "dark": ("text", 0.51)},
}
# The accent and the teal: a base, and states as lightness offsets on the same hue. Chroma is the
# base's, reduced only where sRGB can't show it.
ACCENT = (0.677, 0.201)
TEAL = (0.790, 0.125)
HOVER_LIGHT, HOVER_DARK = -0.060, +0.045   # darker on light surfaces, lighter on dark ones
INK_OFFSET = {"accent": -0.150, "teal": -0.270}  # as text on light surfaces: holds 4.5:1 on every surface, both measures
INK_DARK_OFFSET = {"accent": +0.020}                 # as text on dark surfaces: the accent itself is 4.44:1 on surface by WCAG
INK_CHROMA = {"accent": 0.191, "teal": 0.093}    # sRGB can't show the full chroma at that lightness
# The teal as a UI boundary (the focus line, the border of a focused field). Lighter since v3.7 (Filip,
# 6 November 2026, from Claude Design's 0.66): the lightest that holds 3:1 by both measures on bg and
# surface, where pages, cards and dialogs sit, and on case-surface. On surface-alt and on an orange or
# teal fill it doesn't, so there the focus has a 2 px gap in bg between the control and the line, and
# the line holds against the gap. On dark surfaces the teal itself holds everywhere.
BOUNDARY_OFFSET = {"teal": -0.150}
BOUNDARY_CHROMA = {"teal": 0.110}
# The case surface (tokens v3.3): the background of a conversation inside a case, so the person sees
# they are working in a case and not in a personal conversation. A neutral surface's lightness with a
# little of the teal's chroma on the teal's hue: light at the surface's 0.980, dark at surface-alt's
# 0.205, so every text pair that holds on those holds here too (checked below).
CASE_SURFACE = {"light": (0.980, 0.014), "dark": (0.205, 0.014)}
# Strictly confidential (tokens v3.4): the band above a strictly confidential case, its key icon and
# its label. Dark enough in the light theme for white text, light enough in the dark theme for the ink,
# and as text itself it holds 4.5:1 on every surface. Never alone: the icon and the words are always there.
CONFIDENTIAL = {"light": (0.420, 0.150), "dark": (0.750, 0.120)}
ON_CONFIDENTIAL = {"light": "bg", "dark": "ink"}   # white on the light band, the ink on the dark one
# Tables (tokens v3.6): the header and footer band is the small step from the page, so it is the
# surface (light) or surface-alt (dark) by alias; a hovered row is the neutral hue with a little more
# chroma, a cool blue-grey between the band and the next surface, never a warm tint (a hue near the
# accent's reads as an action) and never the teal (a row is not a system status).
BAND = {"light": "surface", "dark": "surface-alt"}
ROW_HOVER = {"light": (0.965, 0.014), "dark": (0.250, 0.028)}
# The chart palette (tokens v3.4): four series colours, always in this order, used by charts and by
# nothing else. Violet, ochre, sky blue, moss green: chosen for colour-blind separation in both themes,
# with no red and no yellow-green next to each other. Ochre on white is about 2.2:1, so every chart
# carries a legend and a "Show table"; the series are never told apart by colour alone. (L, C, hue).
CHARTS = {
    "chart-1": {"light": (0.520, 0.160, VIOLET_HUE), "dark": (0.580, 0.160, VIOLET_HUE)},
    "chart-2": {"light": (0.760, 0.140, 82.0),       "dark": (0.660, 0.140, 82.0)},
    "chart-3": {"light": (0.620, 0.120, 230.0),      "dark": (0.640, 0.120, 230.0)},
    "chart-4": {"light": (0.620, 0.130, 150.0),      "dark": (0.630, 0.130, 150.0)},
}
# Tokens added after v3.1, with their usage, appended to tokens.json when missing.
NEW_TOKENS = {
    "confidential": (
        "Strictly confidential, and only that (tokens v3.4): the band above a strictly confidential case, "
        "its folder-key icon and its label in lists and filters. Text on the band is on-confidential. As "
        "text or an icon it holds 4.5:1 on bg, surface and surface-alt in both themes. Never alone: the "
        "icon and the words carry the meaning, the colour supports them."),
    "on-confidential": (
        "Text and icons on a confidential fill: white (bg) in the light theme, the ink in the dark theme "
        "(tokens v3.4)."),
    "band": (
        "The header and footer of a table (tokens v3.6): the small step from the page, the surface in the "
        "light theme and surface-alt in the dark theme. Header labels stay text-dim. Never a row's colour."),
    "row-hover": (
        "A hovered table or list row (tokens v3.6): the neutral hue with a little more chroma, a cool "
        "blue-grey, so it is never taken for a header and adds no hue. Never teal, never warm."),
    "chart-1": "First chart series (tokens v3.4). The same violet family as confidential. Charts only.",
    "chart-2": ("Second chart series: ochre (tokens v3.4). About 2.2:1 on white, so a chart always has a "
                "legend and Show table. Charts only."),
    "chart-3": "Third chart series: sky blue (tokens v3.4). Charts only.",
    "chart-4": "Fourth chart series: moss green (tokens v3.4). A fifth series becomes Other. Charts only.",
    "line-raised": (
        "The border of a thing with shadow-raised (tokens v3.8): the line at 0.08 instead of 0.12, so the "
        "border and the shadow don't both draw the same edge. Nowhere else."),
}

# ---------------------------------------------------------------- the type scale (v3.2)
# Every text style a surface may use: (group, size px, line height, weight, extras). Before v3.2
# the brand named seven styles and the chat UI, the setup page, the login page and the website
# each filled the gaps on their own (eighteen sizes in the chat UI, fourteen on the site); these
# are the styles those surfaces turned out to need, named once. A surface uses these and nothing else.
TYPE_SCALE = {
    "h1":          ("Display", "48px", "1.1", 600, {}),
    "h2":          ("Display", "28px", "1.2", 600, {}),
    "title":       ("Display", "22px", "1.2", 600, {}),
    "subtitle":    ("Display", "18px", "1.3", 600, {}),
    "h3":          ("Display", "15px", "1.3", 600, {}),
    "body":        ("Body", "15px", "1.6", 400, {}),
    "control":     ("Body", "14.5px", "1.2", 600, {}),
    "ui":          ("Body", "14.5px", "1.4", 400, {}),
    "body-sm":     ("Body", "13.5px", "1.55", 400, {}),
    "ui-sm":       ("Body", "13px", "1.5", 400, {}),
    "caption":     ("Body", "12px", "1.5", 400, {}),
    "label":       ("Body", "11px", "1.3", 600, {"letterSpacing": "0.04em"}),
    "code":        ("Code", "13.5px", "1.55", 500, {}),   # v3.10
    "wordmark":    ("Wordmark", "22px", "1", 500, {}),
    "wordmark-lg": ("Wordmark", "32px", "1", 500, {}),
}
TYPE_USAGE = {
    "h1": "Hero and page headlines. Scales with clamp(34px, 5.4vw, 54px) on the live site; 48px is the desktop reference size.",
    "h2": "Section headings, on the site and in the product (an empty case's name, the sign-in page's title at full width).",
    "title": "Page and dialog titles in the product (Administration, Usage, a dialog's heading), the setup page's title, the login page's title, the edition cards' names, a key figure in a totals row.",
    "subtitle": "Card and step titles that need more than h3: the site's how-it-works steps and callout values, the FAQ questions.",
    "h3": "Small card titles, chat and conversation titles, component labels.",
    "body": "Default running text: paragraphs on the site, the composer, a field's text, an empty state's introduction.",
    "control": "Buttons, tab buttons, navigation links other than a side menu's, the titles of rows, cards and options: the text of something you act on.",
    "ui": "Compact UI text at the control's size without its weight: status rows, the login page's fields, the rows of the chat's left column.",
    "body-sm": "Secondary body text: chat messages, card copy, dialog text, notices, small buttons and inputs, a tab in the product, the side menu of Administration and the account page (the current item at 600).",
    "ui-sm": "Dense secondary UI text: hints and errors under a field, table cells, menu items and select buttons, the access log, chart tables.",
    "caption": "Fine print, disclaimers, timestamps, metadata under a title, chart legends and axes, text buttons in a list.",
    "label": "Section labels and eyebrow text, set in uppercase in use; also the citation marker in an answer.",
    "code": "Code: a sample of a file, a command. Never a label, never body copy.",
    "wordmark": "The sūveryn wordmark at header scale, next to a 30px mark with a 12px gap. IBM Plex Mono is for the wordmark and for code: never body copy, never UI labels (originally JetBrains Mono; switched for slightly more open spacing at small sizes).",
    "wordmark-lg": "The wordmark as a hero, on the appliance's setup page (26px below 480px). Never elsewhere.",
}

# ---------------------------------------------------------------- corner radii
RADII = {
    "radius-sm":   ("6px", "Buttons, inputs, small interactive controls."),
    "radius-notice": ("8px", "A notice box, and nothing else (tokens v3.9)."),
    "radius-md":   ("10px", "Cards, tiles, dropdown-style surfaces."),
    "radius-lg":   ("14px", "Larger panels, the chat-interface visual card, message bubbles, the message box: it grows "
                            "while someone types, so it is not a pill."),
    "radius-pill": ("9999px", "Chips, pill buttons, avatars."),
}


def radius_group() -> dict:
    return {"tokens": [{"name": n, "value": v, "usage": u} for n, (v, u) in RADII.items()]}


# ---------------------------------------------------------------- depth (v3.8)
# Three levels, and nothing between them. Each is two shadows, a tight one that draws the edge and a wide
# one that lifts: (y px, blur px, alpha in light, alpha in dark). The colour is the ink in the light theme
# and black in the dark one, where the page is nearly as dark as the ink.
SHADOWS = {
    "shadow-raised":  ((1, 2, 0.06, 0.30), (6, 20, 0.08, 0.30)),
    "shadow-overlay": ((2, 4, 0.06, 0.35), (12, 32, 0.14, 0.50)),
    "shadow-dialog":  ((4, 8, 0.06, 0.40), (20, 56, 0.22, 0.65)),
}
SHADOW_USAGE = {
    "shadow-raised": "On the page: the message box, a card in a conversation that asks for an answer, the page that says "
                     "sūveryn didn't load. With line-raised as its border.",
    "shadow-overlay": "Over the page: menus, pop-ups, choice lists.",
    "shadow-dialog": "Stops the page: dialogs, sheets on a phone, drawers.",
}


def shadow_group() -> dict:
    def css(layers, theme):
        L, C = NEUTRALS["ink"]["light"]
        base = f"{L:.4f} {C:.4f} {NEUTRAL_HUE:.2f}" if theme == "light" else "0 0 0"
        return ", ".join(f"0 {y}px {blur}px oklch({base} / {light if theme == 'light' else dark:g})"
                         for y, blur, light, dark in layers)

    return {"rules": ("tokens/palette.py SHADOWS: three levels and nothing between them; the ink with an alpha in the "
                      "light theme, black in the dark one. What isn't named here is flat."),
            "tokens": [{"name": n, "value": {t: css(layers, t) for t in ("light", "dark")}, "usage": SHADOW_USAGE[n]}
                       for n, layers in SHADOWS.items()]}


# ---------------------------------------------------------------- overlay icons (v3.5)
# A small icon over the corner of another (a badge): one fixed size per size of what it sits on, not a
# share of it, so it stays a marker and never becomes unreadable. The icon fills its box; no disc, ring
# or fill; 40 % of the badge sits outside the corner, right and bottom. (name, host px, badge px, stroke)
BADGES = [
    ("badge-icon", "14-20px", 12, 2.5),
    ("badge-avatar-sm", "24px", 13, 2.5),
    ("badge-avatar", "32px", 15, 2.25),
    ("badge-avatar-lg", "48px", 19, 2),
    ("badge-avatar-xl", "96px", 28, 2),
]
BADGE_OUTSIDE = 0.40
BADGE_USAGE = {
    "badge-icon": "On an icon or the brand mark (14 to 20 px): a playbook speaking.",
    "badge-avatar-sm": "On a small avatar (24 px): member stacks, table rows.",
    "badge-avatar": "On an avatar (32 px): the account row, lists.",
    "badge-avatar-lg": "On a large avatar (48 px): settings, the members dialog.",
    "badge-avatar-xl": "On a very large avatar (96 px): the picture dialog.",
}


def badge_group() -> dict:
    return {"rules": ("tokens/palette.py BADGES: one size per host, the icon fills its box, no disc, ring or fill, "
                      f"{round(BADGE_OUTSIDE * 100)} % outside the corner. Colour by meaning: teal-ink when the system "
                      "signals something, text for a role or ownership. On a photo, a 1 px outline in the surface colour."),
            "tokens": [{"name": n, "host": host, "size": f"{px}px", "offset": f"-{round(px * BADGE_OUTSIDE)}px",
                        "strokeWidth": sw, "usage": BADGE_USAGE[n]} for n, host, px, sw in BADGES]}


# ---------------------------------------------------------------- OKLab (Björn Ottosson), sRGB
def _lin(c): return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
def _gamma(c): return 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055


def to_linear_rgb(L, C, H):
    a, b = C * math.cos(math.radians(H)), C * math.sin(math.radians(H))
    l = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s = (L - 0.0894841775 * a - 1.2914855480 * b) ** 3
    return (4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
            -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
            -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s)


def in_gamut(L, C, H) -> bool:
    return all(-1e-6 <= c <= 1 + 1e-6 for c in to_linear_rgb(L, C, H))


def fit_chroma(L, C, H) -> float:
    """The largest chroma up to C that sRGB shows at this lightness and hue."""
    if in_gamut(L, C, H):
        return C
    lo, hi = 0.0, C
    for _ in range(40):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if in_gamut(L, mid, H) else (lo, mid)
    return lo


def srgb(L, C, H):
    return tuple(min(1.0, max(0.0, _gamma(min(1.0, max(0.0, c))))) for c in to_linear_rgb(L, C, H))


def hex_of(rgb): return "#" + "".join(f"{round(c * 255):02X}" for c in rgb)


def oklch_of_rgb(rgb):
    r, g, b = (_lin(c) for c in rgb)
    l = (0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b) ** (1 / 3)
    m = (0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b) ** (1 / 3)
    s = (0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b) ** (1 / 3)
    L = 0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s
    a = 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s
    bb = 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s
    return L, math.hypot(a, bb), math.degrees(math.atan2(bb, a)) % 360


# ---------------------------------------------------------------- the palette
def colour(L, C, H, alpha=None):
    C = round(fit_chroma(L, C, H), 4)
    value = f"oklch({L:.4f} {C:.4f} {H:.2f})" if alpha is None else f"oklch({L:.4f} {C:.4f} {H:.2f} / {alpha:g})"
    hexed = hex_of(srgb(L, C, H))
    return {"value": value, "srgb": hexed if alpha is None else f"{hexed} / {alpha:g}", "L": L, "C": C, "H": H, "alpha": alpha}


def palette() -> dict[str, dict[str, dict]]:
    """token name -> theme -> colour (or an alias, as {"alias": name})."""
    p: dict[str, dict] = {}
    for name, themes in NEUTRALS.items():
        p[name] = {t: colour(L, C, NEUTRAL_HUE) for t, (L, C) in themes.items()}
    for name, themes in ALPHAS.items():
        p[name] = {}
        for t, (base, a) in themes.items():
            b = p[base][t]
            p[name][t] = colour(b["L"], b["C"], b["H"], a)
    aL, aC = ACCENT
    p["accent"] = {t: colour(aL, aC, ACCENT_HUE) for t in ("light", "dark")}
    p["accent-hover"] = {"light": colour(aL + HOVER_LIGHT, aC, ACCENT_HUE), "dark": colour(aL + HOVER_DARK, aC, ACCENT_HUE)}
    p["accent-ink"] = {"light": colour(aL + INK_OFFSET["accent"], INK_CHROMA["accent"], ACCENT_HUE),
                       "dark": colour(aL + INK_DARK_OFFSET["accent"], aC, ACCENT_HUE)}
    p["on-accent"] = {t: {"alias": "ink"} for t in ("light", "dark")}
    tL, tC = TEAL
    p["teal"] = {t: colour(tL, tC, TEAL_HUE) for t in ("light", "dark")}
    p["teal-ink"] = {"light": colour(tL + INK_OFFSET["teal"], INK_CHROMA["teal"], TEAL_HUE), "dark": colour(tL, tC, TEAL_HUE)}
    p["focus"] = {"light": colour(tL + BOUNDARY_OFFSET["teal"], BOUNDARY_CHROMA["teal"], TEAL_HUE), "dark": colour(tL, tC, TEAL_HUE)}
    p["case-surface"] = {t: colour(L, C, TEAL_HUE) for t, (L, C) in CASE_SURFACE.items()}
    p["confidential"] = {t: colour(L, C, VIOLET_HUE) for t, (L, C) in CONFIDENTIAL.items()}
    p["on-confidential"] = {t: {"alias": a} for t, a in ON_CONFIDENTIAL.items()}
    p["band"] = {t: {"alias": a} for t, a in BAND.items()}
    p["row-hover"] = {t: colour(L, C, NEUTRAL_HUE) for t, (L, C) in ROW_HOVER.items()}
    for name, themes in CHARTS.items():
        p[name] = {t: colour(L, C, H) for t, (L, C, H) in themes.items()}
    return p


def type_groups(existing: list[dict]) -> list[dict]:
    """``type.groups`` from TYPE_SCALE, keeping the family each group names in the file."""
    families = {g["name"]: g["family"] for g in existing}
    groups: dict[str, list] = {}
    for name, (group, size, lh, weight, extra) in TYPE_SCALE.items():
        style = {"name": name, "fontSize": size, "lineHeight": lh, "fontWeight": weight, **extra, "usage": TYPE_USAGE[name]}
        groups.setdefault(group, []).append(style)
    return [{"name": g, "family": families.get(g, g.lower()), "styles": styles} for g, styles in groups.items()]


# ---------------------------------------------------------------- contrast, both ways
def blend(c, over):
    """Opaque sRGB of a colour with an alpha over an opaque one."""
    a = c["alpha"] if c["alpha"] is not None else 1.0
    fg, bg = srgb(c["L"], c["C"], c["H"]), srgb(over["L"], over["C"], over["H"])
    return tuple(a * f + (1 - a) * b for f, b in zip(fg, bg))


def ratio_wcag(fg_rgb, bg_rgb) -> float:
    y = [0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b) for r, g, b in (fg_rgb, bg_rgb)]
    hi, lo = max(y), min(y)
    return (hi + 0.05) / (lo + 0.05)


def ratio_oklch(fg_rgb, bg_rgb) -> float:
    """The Design System's measure: luminance as OKLCH lightness cubed."""
    y = [oklch_of_rgb(c)[0] ** 3 for c in (fg_rgb, bg_rgb)]
    hi, lo = max(y), min(y)
    return (hi + 0.05) / (lo + 0.05)


# (foreground, background, needed) per theme; "wash" is the teal at 10 % over bg (the badge).
PAIRS = [
    ("text", "bg", 4.5), ("text", "surface", 4.5), ("text", "surface-alt", 4.5),
    ("text-dim", "bg", 4.5), ("text-dim", "surface", 4.5), ("text-dim", "surface-alt", 4.5),
    ("text-dimmer", "bg", 4.5), ("text-dimmer", "surface", 4.5), ("text-dimmer", "surface-alt", 4.5),
    ("accent-ink", "bg", 4.5), ("accent-ink", "surface", 4.5), ("accent-ink", "surface-alt", 4.5),
    ("teal-ink", "bg", 4.5), ("teal-ink", "surface", 4.5), ("teal-ink", "surface-alt", 4.5), ("teal-ink", "wash", 4.5),
    ("ink", "accent", 4.5), ("ink", "accent-hover", 4.5), ("ink", "teal", 4.5),
    ("control-off", "surface-overlay", 3.0), ("control-off", "bg", 3.0), ("control-off", "surface", 3.0),
    ("focus", "bg", 3.0), ("focus", "surface", 3.0),
    ("text", "case-surface", 4.5), ("text-dim", "case-surface", 4.5), ("text-dimmer", "case-surface", 4.5),
    ("accent-ink", "case-surface", 4.5), ("teal-ink", "case-surface", 4.5), ("focus", "case-surface", 3.0),
    ("on-confidential", "confidential", 4.5),
    ("confidential", "bg", 4.5), ("confidential", "surface", 4.5), ("confidential", "surface-alt", 4.5),
    ("text", "band", 4.5), ("text-dim", "band", 4.5), ("text-dimmer", "band", 4.5), ("focus", "band", 3.0),
    ("text", "row-hover", 4.5), ("text-dim", "row-hover", 4.5), ("text-dimmer", "row-hover", 4.5),
    ("accent-ink", "row-hover", 4.5), ("teal-ink", "row-hover", 4.5),
]
# Reported, not enforced: the chart series against the page. Charts never rely on colour alone
# (legend, Show table), so these are informative; the guidelines say which are weak.
CHART_PAIRS = [(c, bg, 3.0) for c in CHARTS for bg in ("bg", "surface")]


def contrast_table(p, pairs=None):
    rows = []
    for theme in ("light", "dark"):
        for fg, bg, need in (PAIRS if pairs is None else pairs):
            f = p[fg][theme]
            if "alias" in f:
                f = p[f["alias"]][theme]
            if bg == "wash":
                teal = p["teal"][theme]
                bg_rgb = blend({**teal, "alpha": 0.10}, p["bg"][theme])
            else:
                b = p[bg][theme]
                if "alias" in b:
                    b = p[b["alias"]][theme]
                bg_rgb = blend(b, p["bg"][theme])
            fg_rgb = blend(f, {"L": oklch_of_rgb(bg_rgb)[0], "C": oklch_of_rgb(bg_rgb)[1], "H": oklch_of_rgb(bg_rgb)[2]})
            rows.append((theme, fg, bg, need, ratio_oklch(fg_rgb, bg_rgb), ratio_wcag(fg_rgb, bg_rgb)))
    return rows


def main() -> None:
    data = json.loads(TOKENS.read_text())
    p = palette()
    check = "--check" in sys.argv
    problems = []
    for token in data["color"]["tokens"]:
        if token["name"] not in p:
            problems.append(f"{token['name']}: no rule")
            continue
        for theme in ("light", "dark"):
            c = p[token["name"]][theme]
            want_value = f"{{{c['alias']}}}" if "alias" in c else c["value"]
            if check:
                if token["value"][theme] != want_value:
                    problems.append(f"{token['name']} ({theme}): {token['value'][theme]} is not the rule's {want_value}")
            else:
                token["value"][theme] = want_value
                if "alias" not in c:
                    token.setdefault("srgb", {})[theme] = c["srgb"]
                elif "srgb" in token:
                    del token["srgb"]
    want_groups = type_groups(data["type"]["groups"])
    for name, group in (("radius", radius_group()), ("shadow", shadow_group()), ("badge", badge_group())):
        if not check:
            data[name] = group
        elif data.get(name) != group:
            problems.append(f"{name}: tokens.json differs from the rules")
    if check:
        have = {s["name"]: {k: v for k, v in s.items() if k != "usage"} for g in data["type"]["groups"] for s in g["styles"]}
        want = {s["name"]: {k: v for k, v in s.items() if k != "usage"} for g in want_groups for s in g["styles"]}
        for name in sorted(set(have) | set(want)):
            if have.get(name) != want.get(name):
                problems.append(f"type style {name}: {have.get(name)} is not the rule's {want.get(name)}")
    else:
        data["type"]["groups"] = want_groups
        if "focus" not in {t["name"] for t in data["color"]["tokens"]}:
            data["color"]["tokens"].append({"name": "focus", "value": {}, "usage": (
                "Focus rings and the border of a focused field: the teal as a UI boundary. Darkened on light "
                "surfaces so it holds the 3:1 non-text contrast on bg, surface and surface-alt (the teal's "
                "lightness minus 0.218, tokens v3.2); the teal itself on dark surfaces. Was a literal in the "
                "chat UI's CSS, copied by the login theme and the site; one token since v3.2.")})
            for token in data["color"]["tokens"]:
                if token["name"] == "focus":
                    for theme in ("light", "dark"):
                        token["value"][theme] = p["focus"][theme]["value"]
                        token.setdefault("srgb", {})[theme] = p["focus"][theme]["srgb"]
        if "case-surface" not in {t["name"] for t in data["color"]["tokens"]}:
            data["color"]["tokens"].append({"name": "case-surface", "value": {}, "usage": (
                "The background of a conversation inside a case (the pane and its header), so a person sees "
                "at a glance that they work in a case, with its documents and colleagues, and not in a "
                "personal conversation. The surface's lightness (light) or surface-alt's (dark) with a little "
                "of the teal's chroma on the teal's hue (tokens v3.3), so every text colour that holds on "
                "those holds here. Never a fill for controls, never behind personal conversations.")})
            for token in data["color"]["tokens"]:
                if token["name"] == "case-surface":
                    for theme in ("light", "dark"):
                        token["value"][theme] = p["case-surface"][theme]["value"]
                        token.setdefault("srgb", {})[theme] = p["case-surface"][theme]["srgb"]
    if not check:
        names = {t["name"] for t in data["color"]["tokens"]}
        for name, usage in NEW_TOKENS.items():
            if name in names:
                continue
            token = {"name": name, "value": {}, "usage": usage}
            for theme in ("light", "dark"):
                c = p[name][theme]
                token["value"][theme] = f"{{{c['alias']}}}" if "alias" in c else c["value"]
                if "alias" not in c:
                    token.setdefault("srgb", {})[theme] = c["srgb"]
            data["color"]["tokens"].append(token)
    elif missing := [n for n in NEW_TOKENS if n not in {t["name"] for t in data["color"]["tokens"]}]:
        problems.extend(f"{n}: missing from tokens.json" for n in missing)
    rows = contrast_table(p)
    for theme, fg, bg, need, by_l, by_wcag in rows:
        if min(by_l, by_wcag) < need:
            problems.append(f"{theme}: {fg} on {bg} is {by_l:.2f}:1 (OKLCH) / {by_wcag:.2f}:1 (WCAG), needs {need}:1")
    if not check:
        data["version"] = "3.10"
        data["colorRules"] = ("tokens/palette.py: one neutral hue (258°), even lightness steps per theme, hover, "
                              "ink and boundary states as fixed lightness offsets on the accent's and the teal's hue, the case "
                              "surface a neutral lightness on the teal's hue, the violet (confidential, chart-1) on 300° and the "
                              "four chart series fixed, the table band an alias of a surface and the row hover a neutral with a little chroma; "
                              "every colour here is written by that script, not by hand.")
        data["typeRules"] = ("tokens/palette.py TYPE_SCALE: the text styles every surface may use, by name; a "
                             "surface uses these and nothing else. Written by the script, not by hand.")
        TOKENS.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
        print(f"{'theme':5} {'text':12} {'on':16} {'need':>5} {'OKLCH':>7} {'WCAG':>7}")
        for theme, fg, bg, need, by_l, by_wcag in rows:
            print(f"{theme:5} {fg:12} {bg:16} {need:>5} {by_l:>7.2f} {by_wcag:>7.2f}")
        print("\nchart series, informative (legend and Show table always present):")
        for theme, fg, bg, need, by_l, by_wcag in contrast_table(p, CHART_PAIRS):
            print(f"{theme:5} {fg:12} {bg:16} {need:>5} {by_l:>7.2f} {by_wcag:>7.2f}")
    for problem in problems:
        print(problem, file=sys.stderr)
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
