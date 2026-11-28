# 80FEE website — source package

Static, dependency-free HTML, CSS and JavaScript. Built from the supplied 80FEE asset package and approved five-section design. No installation, build step, API keys, or third-party scripts are required. The artwork is local and the layout is not a screenshot.

## Run locally

Extract the ZIP. Open `index.html` in a browser, or serve this folder from a terminal:

```sh
python -m http.server 8000
```

Then open `http://localhost:8000`. On Windows, use `py -m http.server 8000` if `python` is unavailable. Use a localhost server or HTTPS for the clipboard API; a fallback is provided.

## Deploy on GitHub Pages

1. Create a GitHub repository and upload the extracted folder's contents (not the enclosing ZIP or directory).
2. In Settings → Pages, select Deploy from a branch, select `main` and `/ (root)`, then Save.
3. All runtime paths are relative; the site works under a repository subpath. No build command is needed. `.nojekyll` is included.
4. Optionally replace the relative `og:image` in `index.html` with the absolute published URL for reliable social previews.

## Configure before public launch

Edit `config.js`. Set the correct deployed Ethereum token address, verified supply, tax and LP status, plus the actual X, Telegram, DEX Screener and Uniswap HTTPS links. The current values are deliberately null. Unknown supply/tax/LP are displayed as TBD; no fabricated contract or liquidity claim is made. Until configured, trading CTAs scroll to Tokenomics, copy is disabled, and unconfigured social buttons are inactive. Existing Vitalik and essay links come from the supplied research; they were not independently verified in this coding task. The post card is a recreation, not an X embed. The project is unofficial.

## Files

- `index.html`: five sections, accessible markup, SEO metadata, all interface elements.
- `styles.css`: full-width responsive design, desktop sections about 70–80% of viewport, shorter community section, CSS animations, paper transitions and independent artwork layers.
- `app.js`: sticky-navigation active state, mobile menu, scroll parallax, section animations, address validation/copy feedback, and configurable links and token data.
- `config.js`: publication settings.
- `assets/`: supplied raster/SVG art and two derived texture assets. Includes alternate artwork for future revisions.
- `reference/`: approved mockup and placement guide.
- `tests/`: static validation and recorded in-memory Chromium layout checks.

## QA and limitations

Run `python tests/validate.py` to check local references and internal anchor IDs; JavaScript syntax is checked when Node is installed. Chromium rendered the source in memory with local asset bytes at 1440×900, 820×1180 and 390×844; all images decoded, no horizontal overflow or JavaScript errors were detected, all five active tab states and sticky positioning passed. Browser policy in the authoring environment blocked normal URL navigation, so these checks used an in-memory document with equivalent scroll targets. Actual hosted navigation, browser clipboard permission, external link availability and GitHub deployment were not live-tested. Screenshots use reduced motion to show stable final artwork. Continuous motion uses CSS and requestAnimationFrame; coin tilt is a 2D asset with perspective, not a 3D model, and the reading illustration does not have separately articulated hands/pages. The supplied contact-sheet artwork is low-resolution in places, and the taller sections intentionally differ in aspect ratio from the compact approved mockup; pixel-identical high-resolution fidelity is not claimed.

## Targeted visual revision

- Hero: new transparent portrait extracted from the approved design; crystal repositioned behind and beside the subject; portrait anchored to the bottom.
- Origin: quote text remains live and always visible independently of entrance animation.
- History: removed duplicate strips; continuous parchment texture and irregular SVG mask with light fiber edge. Book placement adjusted to avoid the timeline.
- Community: blended artwork from the approved mockup replaces overlapping rectangular layers. The flag is now part of the composite (not independently animated); a subtle Ethereum halo remains animated. Source artwork is limited to the approved mockup resolution.
- Original configuration and tokenomics retained. Tested with local in-memory Chromium at 1440×900, 820×1180 and 390×844; no missing images, JS errors or horizontal overflow. Hosting not tested: direct browser navigation is restricted in this environment.

## History rendering repair
The full-section external SVG mask was removed. The parchment and decorative illustration layers use a URL-free CSS polygon with a rectangular fallback, while the HTML timeline is always visible. The side illustrations come from the supplied approved mockup; the book remains an independent animated layer. The earlier reference images are retained.
