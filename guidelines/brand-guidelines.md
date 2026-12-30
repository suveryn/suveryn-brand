# Sūveryn

AI for work that can't leave the premises.

## What sūveryn is

Sūveryn is private AI for organisations whose work can't leave the premises. It runs on a machine the office controls: on its own premises, or a machine dedicated to the office at an IT partner it chooses, in the EU. It is open source where it touches client data, air-gap capable on the premises and sold through certified partners. Sūveryn Labs supplies no hardware and never hosts it. First market: Belgian notarial offices; then litigation, M&A and IP lawyers. Why it is built this way: [the manifesto](https://github.com/suveryn/suveryn-docs/blob/main/MANIFESTO.md).

Two editions: **Sūveryn Open** (free, self-hosted, AGPL, no user limit) and **Sūveryn Enterprise** (certified builds, support, and the profession packs an office buys, sold through partners).

## Naming

Sūveryn is a phonetic respelling of "sovereign," reflecting the platform's core idea: sovereignty over your own data, on your own premises, under your own control. The macron over the u marks the long vowel sound.

## Positioning

Lead with the benefit, not the architecture. The proposition is **"AI for work that can't leave the premises,"** not "an on-premises, open-source, air-gapped AI platform." On-premises, open source and air-gap capability are the reasons the benefit is credible: they support the pitch, they aren't the pitch itself.

The benefit is control: sūveryn runs under the office's control, on its premises or with an IT partner it chooses. Copy says this first, in the words in *Wording and spelling*, and doesn't lead with "a server in your office", which is only one of the two.

## Tone of voice

Confident, precise, technically credible, understated. Sober rather than hyped: the visual direction (below) is explicitly inspired by enterprise security vendors like Palo Alto Networks, not by consumer AI marketing. Avoid generic AI-hype language ("revolutionary," "game-changing"); avoid over-explaining architecture before stating the benefit.

Always write **"premises,"** plural. "Premise" (singular) means an assumption in English, and the tagline depends on the correct word.

## Wording and spelling

- **Tagline:** "AI for work that can't leave the premises." This exact wording everywhere it appears: the website headline and page title, social images, the web manifest, documentation and repository descriptions. No "Private" in front. "Private AI" is fine as a plain descriptor inside a sentence; it is not part of the tagline. The tagline holds for both places, on the premises and partner-hosted; where the place matters, the next sentence names both.
- **UK English throughout:** organisation, summarise, analyse, colour, grey, licence (the noun; `license` is the verb). Proper names keep their published spelling, such as "Business Source License" and "SIL Open Font License", and so does code, such as the CSS property `color`.
- **The name:** "sūveryn", lowercase and with the macron, everywhere in running text, mid-sentence and in headings included: "Build your own sūveryn appliance", "Is sūveryn open source?". The wordmark is always lowercase, "sūveryn", set in IBM Plex Mono. Plain "suveryn" appears only where a macron cannot: web addresses, repository and file names, email addresses and identifiers. A capital S is used in these cases only:
  - **At the start of a sentence, and where the name opens a label or a string**, which counts as the start of a sentence: page titles ("Sūveryn setup · Welcome"), the installer bar ("Sūveryn installer"), email subjects ("Sūveryn: email test"), package descriptions ("Sūveryn engine: …"), document titles ("Sūveryn Hardware Benchmark") and the alternative name in the website's search data. The chat interface's test in suveryn-core checks this rule.
  - **The organisations:** "Sūveryn Labs" (formally "Sūveryn Labs Ltd") and "the Sūveryn Foundation".
  - **The products:** "Sūveryn Open" and "Sūveryn Enterprise".
  - **Two named works:** "the Sūveryn Manifesto" and "the Sūveryn Design System".
- **Edition names:** "Sūveryn Open" and "Sūveryn Enterprise". Never "Community" or "Commercial" as edition names.
- **Control, in three languages.** The words for where sūveryn runs:

  | | English | Dutch | French |
  |---|---|---|---|
  | The promise | under your control | op een machine die u beheert | sur une machine que vous contrôlez |
  | The two places | on your premises or with an IT partner you choose | bij u of bij een partner van uw keuze | chez vous ou chez un partenaire de votre choix |
  | The two places, short (an ad headline) | On-premises or partner-hosted | Bij u of bij uw partner | Chez vous ou votre partenaire |
  | What it is not | no shared cloud | geen gedeelde cloud | sans cloud mutualisé |

  Never a bare "no cloud": the hosted option runs in a partner's data centre. "Air-gapped" and "offline" describe the premises only.
- **Terms:** "on-premises" as the adjective, with the s (an on-premises platform), in English only: Dutch keeps the loanword "on-premise"; "partner-hosted" as the adjective for the other place (a partner-hosted appliance); "open source" as a noun and "open-source" as an adjective; "air-gapped" as the adjective and "air-gap capable"; "premises" always plural.
- **Legal entity:** "Sūveryn Labs Ltd" in formal text.
- **Dutch and French are formal:** *u* and *uw*, *vous*. Wherever the product, the site or the docs are translated.
- **No em dashes** in any copy: interface, site, docs, commits and PRs. A colon, a comma or two sentences instead.
- **No clichés and no hype** (*Tone of voice*); short sentences that say what a thing does.
- **This section is the one source** for copy rules across the repositories; each repository's `CLAUDE.md` points here, and core's interface checks (`rules.ts`) follow it.

## Visual identity: two themes, not one

Sūveryn runs two genuinely different surfaces, and the token system is built around that split rather than papering over it:

- **Dark** is the brand's primary identity: the marketing site, the enterprise-security visual language, the one most people will first see.
- **Light** is the actual product UI. Chat interfaces are something people read for long stretches; a fully dark app was tested directly against a light one and the light interface won, on readability grounds, independent of brand preference. The product deliberately does not force the marketing site's dark theme onto the thing people work in every day.

Both themes share the same token names and the same accent colours: only the neutrals (bg, surface, the text levels) and the contrast-sensitive aliases (`accent-hover`, `accent-ink`, `teal-ink`) change value between them; `on-accent` is `ink` in both. See `tokens.json` for the exact values; every text colour is checked by OKLCH computation (see *Measuring contrast* below), not assumed by eye.

## Colours are written in OKLCH

Every colour in `tokens.json` is an `oklch()` value (CSS Color 4), written by the rules in `tokens/palette.py` (*The palette's rules* below): lightness 0 to 1, chroma, hue in degrees, and an alpha after `/` for the translucent ones. That is what goes into CSS as it is; browsers have drawn OKLCH since 2023 (Chrome 111, Safari 15.4, Firefox 113), so no fallback is written. Beside each value, `srgb` holds the same colour as sRGB hex (with its alpha), for tools that can't read OKLCH; it is derived, never the source. The two are kept equal by `tokens/to_oklch.py --check`.

Why OKLCH: it is the space the contrast rule already reasons in. A hover state, a dimmer text level or a wash is a change of lightness or alpha on the same hue, visibly even across the orange, the teal and the neutrals, and a future dark theme or a new accent is made the same way. Derived colours in product CSS (a wash of the teal) are written as `oklch()` on the token's own lightness, chroma and hue with an alpha, never as a new hex.

## The one hard contrast rule

**Never put white text on the accent orange or on teal.** Measured the way this system measures contrast (below), white-on-accent is 2.91:1 and white-on-teal 1.93:1: both fail WCAG AA. Every button, chip and badge in this system uses `on-accent` (an alias to `ink`, the same dark neutral in both themes) for text and icons sitting on an accent-filled surface. This is not a stylistic preference; it's a measured fix for a real contrast failure, and it should not be relitigated per-component.

## Measuring contrast

Contrast is measured from OKLCH lightness: a colour's luminance is taken as L³ (L being its OKLCH/OKLab lightness), and the WCAG ratio (Y₁ + 0.05) / (Y₂ + 0.05) is applied. Translucent colours (the text levels, `line`, washes) are blended onto the surface they sit on first. Thresholds are WCAG AA: **4.5:1 for text**, 3:1 for large text and for UI components such as switch tracks and focus borders.

When a colour fails as text, the fix keeps its hue and lowers (light theme) or raises (dark theme) its OKLCH lightness until every surface it's used on passes, reducing chroma only where sRGB can't show it. That is how the `-ink` tokens are made: `teal-ink` from `teal`, `accent-ink` from `accent`. So **use `accent-ink`, not `accent`, for orange text such as links**; `accent` stays for fills, the mark and active states.

Verified pairs (worst case over bg, surface and surface-alt), by this measure and by WCAG's own sRGB formula (the smaller of the two; `tokens/palette.py` prints both for every pair):

| Token | Light | Dark |
|---|---|---|
| `text` | 18.2:1 | 12.8:1 |
| `text-dim` | 5.8:1 | 6.5:1 |
| `text-dimmer` | 4.5:1 | 4.5:1 |
| `accent-ink` | 4.7:1 | 4.8:1 |
| `teal-ink` (incl. on the 10% teal wash) | 4.6:1 | 7.3:1 |
| `on-accent` on `accent` / `accent-hover` | 6.5:1 / 5.1:1 | 6.5:1 / 7.8:1 |
| `control-off` (UI, 3:1) on surface-overlay, dark bg, light bg | ≥ 3.9:1 | ≥ 3.4:1 |
| `focus` (UI, 3:1) on bg, surface | ≥ 3.0:1 | ≥ 7.3:1 |
| `confidential` as text, on bg, surface, surface-alt | 7.4:1 | 6.1:1 |
| `on-confidential` on `confidential` | 8.5:1 | 9.0:1 |
| `text-dimmer` on `band` (a table's header and footer) | 4.6:1 | 5.0:1 |
| `text-dimmer`, `accent-ink`, `teal-ink` on `row-hover` | ≥ 4.5:1 | ≥ 4.8:1 |
| `focus` (UI, 3:1) on `band`, `case-surface` | ≥ 3.0:1 | ≥ 9.3:1 |

## The palette's rules

No colour in `tokens.json` is picked by hand: `tokens/palette.py` holds the rules and writes every value, and `--check` fails when the file and the rules disagree.

- **One neutral hue.** Every grey, from the ink to the white surfaces, sits on 258°, the hue of the dark surfaces (the brand's identity surface), at a small chroma, so a dimmed ink next to a control never looks like a grey from another set.
- **Even lightness steps per theme.** Light surfaces at L 1.000, 0.980 and 0.955; dark surfaces at 0.160, 0.205 and 0.290; the ink at 0.090, the dark text at 0.967. The dim text levels stay alphas of the text, so they follow whatever surface they sit on.
- **States are lightness offsets on the family's hue.** The accent is L 0.677 at 34.6°; its hover is −0.06 on light surfaces and +0.045 on dark ones; as text (`accent-ink`) it is −0.15 on light surfaces and +0.02 on dark ones. The teal is L 0.790 at 188.4°; as text it is −0.27 on light surfaces, and as a UI boundary (`focus`: the focus line and the border of a focused field) −0.15 at chroma 0.11, which holds the 3:1 non-text contrast on `bg`, `surface`, `band` and `case-surface`. On `surface-alt`, and on an orange or teal fill, the focus gets a 2 px gap in `bg` between the control and its line, so the line holds against the gap. Chroma is the base's, reduced only where sRGB can't show it. A future second accent is made the same way.

Changing a rule changes every colour it governs, consistently; that is the point of writing the palette in OKLCH.

## What each colour means

In the product three colours carry meaning, each one thing; everything else is ink on neutral surfaces. This is the product's rule: the chat UI, the web setup, the sign-in and what else runs on an appliance. The website has more room (*On the website*, below). A colour that marks everything marks nothing, and the interface keeps as few colours as it can: a new use of a colour fits this table, or the table changes first.

| Colour | Only for | Never for |
|---|---|---|
| Ink and its greys (`text`, `text-dim`, `text-dimmer`, `line`, `line-raised`, `surface`, `surface-alt`, `band`, `row-hover`) | everything else: text, borders, outlined buttons, a hovered or selected row, navigation, warnings and errors with their icon | |
| Orange (`accent`, `accent-hover`, `accent-ink`) | the one main action of a view or dialog, *New*, send, text actions | navigation, highlighting, selection, hover |
| Teal (`teal`, `teal-ink`, `focus`, `case-surface`) | a system status (below) and keyboard focus | highlighting a row, a selection, a hover, decoration |
| Violet (`confidential`) | strictly confidential | anything else |
| Chart colours (`chart-1` to `chart-4`) | inside a chart and its legend | anything outside a chart |

There is no danger colour. A risky action (delete, switch off, reset) is the orange main action of its dialog like any other; the dialog's sentence says what happens, and the focus starts on *Cancel*.

### The orange: act

- one filled primary button per view (`accent`, text in `on-accent`), *New*, and send;
- text actions in `accent-ink`: links and the verbs you click in a line of text ("Check now", "Remove", "Copy", "Undo", "try again").

Quiet controls stay ink: secondary outline buttons, icon buttons, row menus, switches, tabs. Navigation is never orange: the active tab is underlined in ink, the active item of a side menu has an ink bar and bold text, the current conversation an ink dot.

### The teal: a system status

The teal means *the system vouches for this or is doing it*. In the product UI it is used for exactly these, and nothing else:

- the assistant's mark;
- citation markers in an answer, and the cited passage marked in the source panel;
- a playbook's coverage ("Gedekt");
- system statuses that are good: working, enough space, ready, confirmed, reachable, a checked signature, a loaded model, a backup made, a passed key test, a step that is done; as `teal-ink` text with a check;
- the progress of system work: progress bars (`teal` fill) and spinners;
- keyboard focus (`focus`): the field's look on every control, a 1 px line with a soft 3 px glow; with a 2 px gap in `bg` on an orange or teal fill and on `surface-alt`, so the dark teal never touches orange or teal;
- `case-surface`, the background of a conversation inside a case.

A check icon on its own means such a status. It is never a bullet (a list of steps is numbered) and never sits on a setting: "Administrator: Yes" or "Account: On" is plain ink text, because a person set it and the system doesn't vouch for it. A person's choice has marks of its own, never a check on its own: a tick inside a box for a checkbox, alone or in a group, and for a list that takes several, and a filled dot for a choice of one (the chosen option of a select or a menu, a radio button). Both are ink, never teal: an ink dot, and a ticked box filled with ink, its tick in the page colour. People are not the system either: avatars are ink initials on `surface-alt` with a `line` border, never teal. Filters, chips and the reasoning indicator are ink and neutral surfaces.

Warnings and errors are ink with their own icon (triangle, cross, circle-alert). The brand has no red and no yellow; nothing blocks unless the action is impossible.

### On the website

On the website, teal and orange may also decorate, such as in labels, icons, card borders and taglines. Its links may be teal, and the line under its active tab orange. White text on either colour stays forbidden, as everywhere (*The one hard contrast rule*).

### Notices

One notice box everywhere: `surface-alt` in the light theme and `surface` in the dark theme (one step lighter than both the page and a dialog, which sits on `surface-alt` there), with a `line` border, `radius-notice` (8 px, for notices only), the icon on the left, `body-sm` text. The icon and the colour of the text carry the meaning (`teal-ink` for a good system status, ink otherwise), never the box: no white variant, no heavier border for an error.

### The violet: strictly confidential, and the first chart series

Violet is the second brand colour, on the hue 300°, for two things only:

- `confidential`: the band above a strictly confidential case, its `folder-key` icon and its label in lists and filters. The band's text is `on-confidential` (white in the light theme, the ink in the dark one). Never alone: the icon and the words carry the meaning. Chosen on 27 October 2026 over night blue, aubergine, raspberry, ochre and ink.
- `chart-1`, the first chart series, in the same family.

### The chart palette

Charts use four series colours of their own, always in this order, and nothing else uses them: `chart-1` violet, `chart-2` ochre, `chart-3` sky blue, `chart-4` moss green. They were chosen for colour-blind separation in both themes. Ochre on white is about 2.2:1, so every chart has a legend and *Show table*, and the series are never told apart by colour alone. A fifth series becomes "Other". `tokens/palette.py` prints their contrast against the page for information; it doesn't enforce it.

### Tables

A table's header and its footer sit on `band`, the small step from the page (the surface in the light theme, surface-alt in the dark theme), with `text-dim` labels. Rows stay on the page colour, without stripes. A hovered row is `row-hover`: the neutral hue with a little more chroma, a cool blue-grey, so it is never taken for the header and adds no hue. A selected row has an ink bar on its left; a row that needs attention says so in ink with its icon. A row is never teal and never warm: the only teal on a row is keyboard focus.

### The case surface

`case-surface` sits at the surface's lightness (light) or surface-alt's (dark) with a little of the teal's chroma on the teal's hue, so every text colour that holds on those surfaces holds on it too; `tokens/palette.py` checks the pairs. It is a background only: never a fill for controls, never behind a personal conversation.

## Typography

Three families, three distinct jobs, never swapped:

- **Space Grotesk**: headings and display text. Tested directly against IBM Plex Sans (the mono's own sibling family) for full tonal consistency with the wordmark, and deliberately kept: Space Grotesk's rounder, slightly more characterful letterforms read as a touch more approachable than the otherwise serious palette, which was judged a feature, not a drift from the brand.
- **Inter**: all body copy and UI text. The workhorse. Everything that isn't a heading, code or the wordmark.
- **IBM Plex Mono**: the wordmark, and code: code should look like code. Chosen over JetBrains Mono for its slightly more open spacing at small sizes. Using this font anywhere else (labels, body copy) is a brand violation, not a style choice.

### The type scale

Every text style a surface may use is named in `tokens.json` (`type.groups`), written by `tokens/palette.py` from `TYPE_SCALE`, and checked by `--check`. A surface uses these and nothing else: no size that isn't on this list. These fifteen are the styles the chat UI, the appliance's setup page, the login page and the website need, named once.

| Style | Family | Size | Line height | Weight | Used for |
|---|---|---|---|---|---|
| `h1` | Space Grotesk | 48px | 1.1 | 600 | Hero and page headlines (the site scales it with `clamp(34px, 5.4vw, 54px)`) |
| `h2` | Space Grotesk | 28px | 1.2 | 600 | Section headings |
| `title` | Space Grotesk | 22px | 1.2 | 600 | Page and dialog titles in the product, the setup and login titles, edition cards, a key figure |
| `subtitle` | Space Grotesk | 18px | 1.3 | 600 | Card and step titles that need more than h3, FAQ questions |
| `h3` | Space Grotesk | 15px | 1.3 | 600 | Small card titles, conversation titles, component labels |
| `body` | Inter | 15px | 1.6 | 400 | Running text, the composer, fields |
| `control` | Inter | 14.5px | 1.2 | 600 | Buttons, tabs, navigation links other than a side menu's, the titles of rows and options |
| `ui` | Inter | 14.5px | 1.4 | 400 | Compact UI text at the control's size: status rows, the login page's fields, the rows of the chat's left column |
| `body-sm` | Inter | 13.5px | 1.55 | 400 | Chat messages, card copy, dialog text, notices, small buttons, the side menu of Administration and the account page (the current item at 600) |
| `ui-sm` | Inter | 13px | 1.5 | 400 | Hints and errors, table cells, menu items, the access log |
| `caption` | Inter | 12px | 1.5 | 400 | Fine print, timestamps, metadata, chart legends and axes |
| `label` | Inter | 11px | 1.3 | 600, uppercase, 0.04em | Section labels, eyebrows, the citation marker |
| `code` | IBM Plex Mono | 13.5px | 1.55 | 500 | Code: a sample of a file, a command |
| `wordmark` | IBM Plex Mono | 22px | 1 | 500 | The wordmark at header scale |
| `wordmark-lg` | IBM Plex Mono | 32px | 1 | 500 | The wordmark as a hero, on the setup page only |

In CSS the styles are variables generated from the tokens (`--text-body`, `--text-ui-sm`, and so on, each a size, with the line height and weight beside it), so a stylesheet says which style a thing has rather than how many pixels it is. Weight and colour may vary within a style (a `body-sm` at 600 is a small emphasised line; `caption` in `text-dim` is the usual metadata); size and family may not.

## Spacing: a 4 px grid

Every distance and size on a surface is a step of 4 px: margins, padding, gaps, offsets, and the width and height of a control, an icon tile or a column. The spacing tokens are those steps, named once (`space-1` 4 px, `space-2` 8, `space-3` 12, `space-4` 16, `space-5` 20, `space-6` 24, `space-8` 32, `space-10` 40, `space-12` 48, `space-16` 64), and a stylesheet uses a token where one exists. A size with no token (a 44 px control, a 36 px icon tile, a 28 px card padding) is still a multiple of 4.

Three things are not on the grid, on purpose:

- **Lines and strokes:** a 1 px border, the 1.5 px ring of a radio or checkbox, a focus ring.
- **Optical nudges of 1 to 3 px:** a dot lowered to sit on the first line of its label, an icon raised to the text's centre.
- **A padding one less than a step (7, 11, 15 px)** where a 1 px border makes up the rest, so the box itself stays on the grid: a 44 px field is 20 px of text, 11 px of padding and a 1 px border on each side.

Type has its own scale (above), and corner radii (`radius-sm` 6 px, `radius-notice` 8, `radius-md` 10, `radius-lg` 14) round corners rather than space things, so neither follows the grid. When a value falls between two steps, it takes the one that is a multiple of 8 (6 becomes 8, 10 becomes 8, 14 becomes 16), unless that visibly breaks the layout. The grid holds on the boards as well as in the code, so the two measure the same (decided 8 November 2026).

## Depth

The product is flat: a step in tone and a hairline (`line`) separate one area from the next. A shadow says one thing only: this lies above the page. There are three levels and nothing between them, the `shadow` group in `tokens.json`, written by `tokens/palette.py` from `SHADOWS` and checked by `--check`.

| Token | Level | Only for |
|---|---|---|
| `shadow-raised` | on the page | the message box, a card in a conversation that asks for an answer, the page that says sūveryn didn't load |
| `shadow-overlay` | over the page | menus, pop-ups, choice lists |
| `shadow-dialog` | stops the page | dialogs, sheets on a phone, drawers |

- **Everything else is flat:** the side column, the header, panels, tables, tiles, messages, notices, buttons and fields.
- **A raised thing has a softer border**, `line-raised` (the line at 0.08 instead of 0.12), so the border and the shadow don't both draw the same edge.
- **The colour** is the ink with an alpha in the light theme and black in the dark one; never orange, never teal. The value goes into CSS as it is and has no `srgb` beside it.
- **In the dark theme a shadow hardly shows**, so a menu or a dialog there also sits on `surface-alt`, one step lighter than `bg`, with a `line` border. On `case-surface`, which is as light as `surface-alt`, only the border and the shadow set it apart.
- **A ring is a line, not a level:** the focus ring, or the ring around a selected card, may be drawn with `box-shadow` too. On a raised thing, the focus ring is drawn together with its shadow and doesn't replace it.
- **A screen has no shadow value of its own.** A new level is added here first, with its rule.

A small fixed scale is how design systems do this; the names *raised* and *overlay* are [Atlassian's](https://atlassian.design/foundations/elevation).

## Iconography

**Lucide** (ISC licence, MIT-compatible; the subset of icons derived from Feather is MIT) is the icon library for all UI chrome: navigation, buttons, status indicators. This was decided after a separate design-system export surfaced "Untitled UI" as the apparent icon set in use, which turned out to be a paid, commercially licensed kit with no confirmed rights to reuse outside its original project. What was actually doing the visual work in that export was Lucide, used as a free stand-in because it shares Untitled UI's stroke style, so Lucide became the real, permanently-adopted choice rather than chasing a licence sūveryn never had. Both licences are permissive but require the copyright and permission notice to travel with copies, so keep Lucide's licence text with any distributed copy of the icons (the site and the chat visual embed several as inline SVG).

The brand mark itself (below) is not from Lucide and is never swapped for a generic icon.

### Overlay icons

A small icon over the corner of another says one thing about it: the system speaks for a playbook, a
person is an administrator or manages a case, a conversation was shared. Every overlay follows one rule, so they read
as one family wherever they appear. The sizes are the `badge` group in `tokens.json`, written by
`tokens/palette.py` from `BADGES` and checked by `--check`.

| Token | On | Badge | Outside the corner | Stroke |
|---|---|---|---|---|
| `badge-icon` | an icon or the brand mark, 14 to 20 px | 12 px | 5 px | 2.5 |
| `badge-avatar-sm` | a small avatar, 24 px | 13 px | 5 px | 2.5 |
| `badge-avatar` | an avatar, 32 px | 15 px | 6 px | 2.25 |
| `badge-avatar-lg` | a large avatar, 48 px | 19 px | 8 px | 2 |
| `badge-avatar-xl` | a very large avatar, 96 px | 28 px | 11 px | 2 |

- **One size per host, never a share of it.** On a larger host the badge is relatively smaller: it is a
  marker, not a scaled copy, and it never becomes unreadable.
- **The icon fills its box.** No disc, ring or fill, and no icon drawn smaller inside its box.
- **40 % outside the corner**, right and bottom.
- **Colour by meaning**: `teal-ink` when the system signals something (a playbook speaking); `text` for a role or ownership (administrator, case manager, the owner of a
  shared conversation).
- **The one exception: a photo.** On an avatar with a picture, the icon gets a 1 px outline in the
  surface colour, or its line disappears into the photo. On a plain surface that outline is invisible,
  so the badge still reads bare.
- **The icons**, from Lucide: `route` for a running playbook (on the brand mark), `shield` for an
  administrator, `folder` for a case manager, `message-square` for the owner of a shared conversation.

## The brand mark

A rounded square containing a short horizontal bar above a small square: read as a roof over a room, over the premises. Delivered as real asset files, not re-derived:

- [`logo/suveryn-icon.svg`](../logo/suveryn-icon.svg): the full icon, single-ink orange
- [`logo/suveryn-logotype-dark-bg.svg`](../logo/suveryn-logotype-dark-bg.svg): icon + wordmark lockup, for dark surfaces
- [`logo/suveryn-logotype-light-bg.svg`](../logo/suveryn-logotype-light-bg.svg): icon + wordmark lockup, for light surfaces
- [`logo/favicon.svg`](../logo/favicon.svg): the icon tuned for browser-tab sizes (16 to 48px)
- [`logo/apple-touch-icon.png`](../logo/apple-touch-icon.png): the icon in orange on an opaque white tile, 180px, for iPhone and Android home screens
- [`logo/icon-192.png`](../logo/icon-192.png), [`logo/icon-512.png`](../logo/icon-512.png): the same, 192 and 512px, for a web app manifest (also as maskable icons: the mark stays inside the safe zone)
- [`logo/suveryn-github-avatar.png`](../logo/suveryn-github-avatar.png): the icon on a dark tile, 512px, for the GitHub organisation

The favicon and app icons use the same shapes with strokes about 20% heavier, so the bar and the box stay readable at 16px. That optical adjustment is the only permitted change to the mark; never redraw it.

App icons are orange on white, like the favicon on a light page: Google Search and other places that show a site's icon may pick the largest one offered, so every icon a site offers shows the mark the same way. The dark tile is kept only for the GitHub avatar.

Nav/header usage: 30px icon, 22px wordmark, 12px gap between them: this exact ratio is the live site's own header and should be matched wherever the lockup appears at a comparable scale, not re-proportioned per instance.

## A named interaction pattern: no assistant bubble

The chat interface deliberately does not give the assistant's reply a message bubble: only the user's turn gets one. This is the interface's most recognisable trait, chosen because it reads as a considered answer sitting on the page rather than a chat-widget reply in a box. The chat interface in [suveryn-core](https://github.com/suveryn/suveryn-core) implements both halves (`UserMessage` and `AssistantMessage` in `packages/chat-ui`); they are not interchangeable, and giving the assistant a bubble "for symmetry" undoes the reason this pattern was chosen.

File attachments belong with the message that introduces them (the user's turn), not retrofitted onto the reply as a citation: a citation and an attachment are different things and should not share one visual treatment.

## One look for every message

Every conversation is drawn the same way, personal or in a case, on a wide screen or a phone.

| Part | Look |
|---|---|
| A person's message | `surface-alt` (dark theme: `surface`, because `case-surface` is as light as `surface-alt` there), no border, `radius-lg`, 16 px of padding all round |
| Sūveryn's answer | no bubble (above) |
| Name and time under a message | `caption` in `text-dimmer` |
| A file on a message | `bg`, a `line` border, `radius-sm`, `caption` |
| A card that asks for an answer | `bg`, a `line-raised` border, `radius-md`, `shadow-raised` |
| The message box (the composer) | `bg`, a `line-raised` border, `radius-lg`, `shadow-raised`; not a pill, on a phone either: it grows while someone types |

A message is flat, because it is the record of what was said. What still asks something of the person is raised (*Depth*).

## Further reading

The full reasoning behind the decisions summarised here (the naming history, the competitive landscape, the commercial model, the open items) is in sūveryn's strategic plan, a private document. This page documents the system as built.
