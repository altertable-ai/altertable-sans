# Altertable Sans

An open-source sans-serif typeface for interfaces and the web, with broad
proportions, open counters, and tabular numerals. Available in five Text weights
with matching italics, plus a Regular Display style.

**Version 1.001 · 11 static styles · SIL Open Font License 1.1**

The family is in active development. You can use and modify it, but expect changes
to letterforms, spacing, and metrics before a stable release.

![Altertable Sans 1.001 specimen](proofs/v1.001/proof.png)

## Optical revision in 1.001

The upright `g` has a single-storey bowl and an open, returning descender.
New Light and Bold masters control the shoulder and tail through the five
Text weights and Regular Display. The `e` has a narrower bowl and a lighter
crossbar. In Text Bold its ink width is 502 units, close to the 493-unit `a`,
and its crossbar is 101 units thick. The same drawing supplies the right
half of `æ` and `œ`. The lining
`6` and `9` ease into their diagonal terminals. Straight-sided capitals keep
consistent bearings from Light through Bold. The `r` has a tighter right
bearing and separate adjustments before rounds and stems. In Text Regular
the right bearing is 20 units, with another 20 units of tightening in `ro`.

The pound sign and braces have new joins. The section sign keeps daylight
through its middle, and the euro and yen retain two distinct bars at Bold.
Commas have a visible tail at every weight. Acute and grave accents have a
steeper, tapered cut. Ring accents have a round counter, and acute accents on
L follow the stem. Kerning now accounts for the two
different sides of ligatures such as `Æ` and for the height and width of
accents beside the `f` crown.

The exported fonts and UFOs use editable quadratic Béziers. The Regular
capital O now has 56 points, including 28 controls. Its previous outline used
192 on-curve points. The weight progression was proofed in all five uprights and
all five italics, alongside Regular Display.

Compare [outlines, characters and weights](proofs/v1.001/details.png) and
[headings, paragraphs, UI labels and numerical tables](proofs/v1.001/interface.png).
The [word-spacing comparison](proofs/v1.001/word-spacing.png) shows “Étage” and
“through” before and after the final drawing and spacing pass.
The [Étage comparison](proofs/v1.001/etage.png) shows the revised `g` and `e`
at heading and reading sizes on light and dark backgrounds.
The [lowercase comparison](proofs/v1.001/lowercase.png) shows how the round
letters sit beside `e` in “public budget” and “booked rooms.” In Text Bold the
ink widths of `b d p q` went from 542 to 518 units. The `o` went from 542 to 520.
The joins in `h m n u` have more clearance, the spine of `s` is lighter,
and `j` and `y` descend to within three units of `p`. The
[family word proof](proofs/v1.001/lowercase-words.png) sets all 26 basic
lowercase letters in words on both backgrounds in all 11 styles. The
[extended lowercase proof](proofs/v1.001/lowercase-latin.png) covers the full
encoded lowercase repertoire, including the micro sign and ordinals in context.
The [glyph sheets](proofs/v1.001/glyphs/) include all 434 glyphs in each style,
including combining marks and unencoded alternates.

## Google Fonts engineering update in 1.000

Version 1.000 adds the missing Latin Core characters, Welsh and additional Latin
letters, fixes metadata and style linking, and exports editable UFO sources.
The version follows Google Fonts' numbering requirements; the design remains
experimental. Book (450) has been removed. Use Regular (400) or Medium (500)
instead. SemiBold filenames now use the canonical `SemiBold` spelling.

Heavy percent, at-sign, and section-sign counters are corrected. Combining
commas are more compact, and rounded contours are cleaned without changing
text advances. Typographic line metrics remain unchanged.

## Get the fonts

The [fonts directory](fonts/) contains ready-to-use files:

- **TTF** for desktop applications. Download the styles you need and install them
  through your operating system's font manager.
- **WOFF2** for self-hosted websites.

To download the whole project, use GitHub's **Code → Download ZIP**, or clone it:

```sh
git clone https://github.com/altertable-ai/altertable-sans.git
cd altertable-sans
```

No build step is required to use the included fonts.

## Styles

| Family | Style | Weight | Upright | Italic |
| --- | --- | --- | --- | --- |
| Text | Light | 300 | ✓ | ✓ |
| Text | Regular | 400 | ✓ | ✓ |
| Text | Medium | 500 | ✓ | ✓ |
| Text | SemiBold | 600 | ✓ | ✓ |
| Text | Bold | 700 | ✓ | ✓ |
| Display | Regular | 400 | ✓ | — |

Text has more spacing and slightly stronger strokes than Display. Capital I
has crossbars, lowercase l has an exit stroke, and zero has a dot. The uprights
pair a double-storey `a` with a single-storey `g`. The italics have their own
single-storey `a` and `g` drawings and a 10° inclination. All styles are static.

## Use on the web

Copy [altertable-sans.css](altertable-sans.css), the `fonts/` directory, and
[OFL.txt](OFL.txt) into the same directory on your site. Load the stylesheet:

```html
<link rel="stylesheet" href="/fonts/altertable-sans/altertable-sans.css" />
```

```css
body {
  font-family: 'Altertable Sans', system-ui, sans-serif;
  font-weight: 400;
}

h1, h2 {
  font-weight: 500;
}

em {
  font-style: italic;
}
```

The stylesheet declares all ten Text faces. Browsers fetch only the faces
needed by the page. It uses `font-display: optional`, so a slow first load may
retain the fallback font. You can change that policy to suit your site.

Display is supplied separately as `AltertableSansDisplay-Regular.woff2`; add an
`@font-face` declaration under a separate family name if you want to use it.
Keep a fallback stack for characters outside the font's coverage.

### Numeral spacing

Figures are tabular by default: every digit has the same advance for aligned
columns. The tabular `1` has a short base to balance its otherwise narrow shape.
Use proportional figures for running text; they include a narrower footless `1`
and optically spaced digits, periods, and commas.

```css
.price-in-text { font-variant-numeric: proportional-nums; }
.numeric-column { font-variant-numeric: tabular-nums; }
```

These use the font's `pnum` and `tnum` OpenType features. Compare the 0.011 default
with both 0.012 options in [figure-spacing-proof.html](figure-spacing-proof.html).

## Character coverage

Each style supports **420 Unicode characters**: printable ASCII, all letters in
Latin-1 and Latin Extended-A, Romanian comma-below letters, capital sharp S,
punctuation, currencies, arrows, mathematical symbols,
and spacing characters. Numerals are tabular by default, with a dotted zero for identifiers. Kerning includes
accented variants of the supported letter pairs.

See [coverage.json](fonts/coverage.json) for the exact character set in each style.
Coverage is not a claim of complete language support (for example, Vietnamese
and non-Latin scripts still require fallback). Fourteen zero-width combining
marks are supported: grave, acute, circumflex, tilde, macron, breve, dot above,
diaeresis, ring above, double acute, caron, comma below, cedilla, and ogonek.
OpenType `ccmp`, `mark`, and `mkmk` handle canonical compositions, dot removal
on accented i/j, and mark attachment/stacking. Windows clipping bounds allow
for two stacked marks while typographic line metrics remain unchanged;
arbitrary stacks still need suitable layout space.

## Preview

Serve the checkout locally:

```sh
python3 -m http.server 8768
```

Open <http://localhost:8768/specimen.html> to explore the current font:

- Editable headlines and paragraphs at reading and display sizes.
- All Text weights and italics, plus Regular Display.
- Proportional figures in text and tabular figures in aligned columns.
- Character coverage, accents, and combining marks.
- Altertable brand examples on light and dark surfaces, including metrics and
  interface labels.

The [static specimen](proof.png) is also included. Proofs render
HarfBuzz-shaped glyphs through FreeType, including substitutions and mark
offsets; they are not a substitute for browser/platform testing.

## Build from source

Use Python 3.12 with a virtual environment:

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python build.py
python verify.py
python -m unittest discover -v
python proof.py
python proof_latin.py
python proof_readability.py
python proof_googlefonts.py
```

On Windows, activate the environment with `.venv\Scripts\Activate.ps1` in
PowerShell instead of `source`.

The build writes TTF and WOFF2 files plus the coverage manifest into `fonts/`.
Verification checks character coverage, font metadata, metrics, curved contours,
clipping, every compiled kerning pair, and byte-identical rebuilds. GitHub Actions runs the build,
verification, and proof renderers on each push and pull request. The CI matrix
also loads the WOFF2 fonts in Chromium, Firefox, and WebKit on Linux, macOS, and
Windows, checking all Text weights/italics, canonical shaping, tabular numbers,
mobile/desktop overflow, light/dark presentation, and download-failure fallback.
Screenshots and measured widths are uploaded as workflow artifacts.
A separate CI job compiles the checked-in UFOs with Fontmake and compares their
outlines, metrics, coverage, and shaping with the distribution.
The tested font distribution is also uploaded as the `font-distribution` artifact.

To reproduce the matched optical comparisons with the original 1.000 binaries,
run these commands from the checkout using the build environment above.

```sh
baseline_dir=$(mktemp -d)
git archive 9cd81ca fonts | tar -x -C "$baseline_dir"
python proof_optical.py --before "$baseline_dir/fonts" --out proofs/v1.001 --atlas
```

Pass intermediate font directories with `--word-before` for the spacing proof,
`--etage-before` for the `g` and `e` comparison, and `--lowercase-before` for
the lowercase word comparison.

### Google Fonts readiness

After the build and test matrix passes, CI runs FontBakery's `googlefonts`
profile against the tested TTFs, separately for Text and Display. Download
`googlefonts-readiness-Text` and `googlefonts-readiness-Display` from the workflow
run for HTML and JSON reports. FAIL, FATAL, and ERROR results fail CI and block
GitHub Releases; warnings remain advisory. Reports are artifacts, not committed
source files.

To reproduce the checks locally, use a separate Python 3.12 environment so QA
dependencies do not change the font build environment. Run from this Git
checkout with Git installed so FontBakery can locate the root license file:

```sh
python3.12 -m venv /tmp/altertable-googlefonts-qa
/tmp/altertable-googlefonts-qa/bin/python -m pip install -r requirements-googlefonts.txt
mkdir -p /tmp/altertable-googlefonts-reports
for family in Text Display; do
  /tmp/altertable-googlefonts-qa/bin/fontbakery check-googlefonts \
    --no-progress --no-colors --timeout 30 --error-code-on FAIL \
    --html "/tmp/altertable-googlefonts-reports/$family.html" \
    --json "/tmp/altertable-googlefonts-reports/$family.json" \
    fonts/AltertableSans"$family"-*.ttf
done
```

The 1.001 Text and Display reports contain zero failures, errors or fatal
results. Eight advisory checks remain across the family. Three flag points
near alignment zones, nearly collinear vectors and short segments. Three concern contour
counts, caron forms and the encoded soft hyphen. The remaining two concern
Google Fonts subset coverage and the unregistered `ATBL` vendor ID.
The profile skips catalog checks that require a `google/fonts` submission
directory. Before submission, complete
the catalog metadata and designer attribution with the Google Fonts team, sign
the contributor agreement, and confirm the remaining design-review items.
Follow the [Google Fonts onboarding guide](https://googlefonts.github.io/gf-guide/onboarding.html)
and open an Add Font issue before proposing a PR to `google/fonts`. Submission
automation is deferred until the family is ready for review.

### Releases

Push a version tag matching the font metadata (for example, `v1.000`) to publish
a GitHub Release. The tag runs the same build and tests on all three operating
systems; publication only proceeds when the entire matrix passes. A mismatched
tag fails verification. The release includes a ZIP of the tested TTF/WOFF2 fonts,
coverage manifest, stylesheet, license, and README, plus `SHA256SUMS`.

After updating `VERSION` in `sources/font_metadata.py`, rebuilding the fonts, and committing
the release changes:

```sh
git tag -a v1.000 -m "Altertable Sans 1.000"
git push origin v1.000
```

Use the new version in place of `v1.000` for subsequent releases. Branch pushes,
pull requests, and manual workflow runs build and test without publishing.

Run the browser checks locally with:

```sh
npm ci
npx playwright install --with-deps chromium firefox webkit
npm run test:browser
```

[The interface proof](browser-proof.html) is a typography test fixture. It does
not replace an acceptance pass over every product screen. A local query-screen
Storybook pass is also used during this release's review.

### Editable sources

The Python drawings in `sources/` are the procedural design source. Running
`python build.py` regenerates both the distribution fonts and the UFOs in
`sources/ufo/`. UFOs contain editable outlines, character maps, metrics, naming,
and OpenType feature source. **Regeneration overwrites edits made directly to
those UFOs**, so keep any intentional UFO edits in version control.

To compile the checked-in UFOs without regenerating them, use a separate Python
3.12 environment and the standard Fontmake pipeline:

```sh
python3.12 -m venv /tmp/altertable-ufo-build
/tmp/altertable-ufo-build/bin/python -m pip install -r requirements-source.txt
/tmp/altertable-ufo-build/bin/python sources/build.py --output-dir /tmp/altertable-ufo-fonts
```

The generator expands the original centerlines and interpolates filled masters
for the lowercase bowls, shoulders, hooks and diagonals. It fits quadratic
Béziers to the unrounded boundaries,
preserving straight edges, corners and extrema before rounding to the
TrueType grid. The UFOs store the same on-curve points and control points as
the distribution fonts.

## Contributing

[Issues](https://github.com/altertable-ai/altertable-sans/issues) and pull requests
are welcome. Useful reports include the text being rendered, style and weight,
font size, operating system, application or browser, and a screenshot.

For drawing or spacing changes, edit the sources, rebuild the fonts, run
`verify.py`, and include before-and-after specimens at both text and display
sizes. Include regenerated font files and the coverage manifest with your change.

Current priorities include broader Latin coverage, language-specific refinement,
hinting and cross-platform rendering. The shipped styles use unhinted outlines
with TrueType dropout control.

## Design notes

Altertable Sans began as an exploration of broad grotesk proportions inspired
by Anthropic Sans. Its source drawings are original; no third-party font
outlines or metrics are imported into the build. This project is not affiliated
with Anthropic or BSPK, and no proprietary reference font is distributed.

## License

Fonts and project sources are licensed under the
[SIL Open Font License 1.1](OFL.txt). There are no Reserved Font Names.
Keep the copyright notice and license with redistributed font files; see the
license for the full terms.

Copyright 2026 The Altertable Sans Project Authors.
