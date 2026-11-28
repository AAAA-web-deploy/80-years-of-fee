# Section placement and animation guide

Reference widths: the approved mockup is 1024px wide, with nav 0–53, hero 53–374, origin 374–716, history 716–1018, tokenomics 1018–1277, and community 1277–1536. Use those crops for visual comparison. At desktop size use full-width sections, no boxed outer layout. Extend section height to about 80svh as planned (community ~52svh), adjusting positions responsively; do not vertically distort the reference. The following percentages are inferred from the mockup, not exact final browser coordinates.

## Navigation — pinned
- `01_brand/wordmark.svg`: left, followed by thin white divider and live text “80 Years of FEE”. Reference: `00_reference/detail_nav_wordmark.png`.
- Center: Home, Origin, History, Tokenomics, Community. Right: orange gradient Buy $80FEE + external icon.
- CSS: dark navy 64px sticky/fixed navigation; orange active underline. Use IntersectionObserver or scroll position for active tab, click scroll to section, collapse into menu on narrow screens. Buttons remain HTML links/buttons, not image screenshots. For pinned nav, offset scroll by its actual height.

## Hero — sky, portrait, title and classical building
- `03_backgrounds/hero_sky.jpg`: background cover; keep center bright for readable title.
- `02_characters/vitalik_hero.png`: bottom left, width ~38%; crop at section bottom. `05_effects/ethereum_glow.png`: left upper area, width ~11%, independent layer.
- `04_objects/fee_building.png`: right, width ~28%; align right/bottom, keep flag visible. Alternate `fee_building_scene.jpg` can be used as framed visual if necessary.
- `01_brand/anniversary_title.svg` or `anniversary_title_mockup_extract.png`: right center, approx 50–55% wide. Editable text preferable for clarity. Live subtitle: “80 years of freedom. One post. A new meme.”
- CTA: “Get $80FEE” with external arrow, “The Full Story” with downward arrow. Render via CSS primitives. Don't bake into background.
- Animation: staged headline reveal (0–80 optional), subtle cloud parallax and ETH glow pulse, portrait/building translate 12–20px on scroll, title fade in. Avoid animation affecting layout.

## Origin — navy paper and Vitalik reading
- `03_backgrounds/navy_texture.jpg`: cover, with deep navy overlay.
- `02_characters/vitalik_reading.png`: center, lower aligned, width ~33%. This includes book. The standalone open/closed books can animate separately if desired.
- Left live editorial heading: “The post that started it all.” Body source attribution, and `05_effects/quote_paper_blank.png` under the exact quote. Add orange left brush stroke via CSS.
- Right: live X-style white reply card with avatar `02_characters/x_avatar_reference.png` (illustrative), handle, quote, article link preview, date. Use `00_reference/detail_x_post_card.png` for geometry, not an actual X screenshot. Link through to source from content config. Distinguish recreated presentation from original.
- Buttons View on X, Read the Essay, external icons. `05_effects/torn_paper_top.png` and `_bottom.png` or blank paper tear for section edges; use absolute layers and stretch horizontally. Add newspaper scrap from `03_backgrounds/newspaper.jpg`, rotated with torn mask.
- Animation: reader rises subtly from bottom, card slides in, book opens via CSS perspective or separate cover/open PNG crossfade. Quote should remain readable immediately if reduced-motion.

## History — parchment and timeline
- `03_backgrounds/parchment.jpg` full width; warm cream overlay. `05_effects/torn_paper_top.png`, `_bottom.png` on section boundaries.
- Bottom left: `04_objects/history_building_scene.jpg`, `historical_crowd.png`, `archival_photo.png`; illustrative, fade edges with CSS mask. Right/top: `book_cover.png` rotated slightly; right `ethereum_glow.png` and `particles.png`, with navy transition overlay.
- Live heading: “From 1946 to 2026”. Three evenly spaced columns: 1946 FEE Founded; 2014 The Essay; 2026 Vitalik’s Reply. Render orange timeline line/dots and body text in CSS. The 2026 event is Vitalik recommending the essay, not verified support or launch of this token.
- Scroll animation: extend timeline line via scaleX, stagger entries, parallax book and archival photos, crossfade toward blue crystal. On mobile stack timeline vertically.

## Tokenomics — commemorative coin
- `03_backgrounds/navy_texture.jpg` with deep navy gradient. Center `04_objects/coin_front.png` atop `rock_base.png`. `coin_angle.png` and `coin_edge.png` are alternate frames, not a continuous 3D model. Gold light `05_effects/lens_flare.png`, sparks and laurel optional.
- Left: giant orange italic “$80FEE”, title and description. Right: 2×2 live data cards with Ethereum, supply, tax, liquidity icons; contract label and copy control. Render unknowns as TBD / Not announced, not mockup sample values. Keep copy disabled until address is present. Use `00_reference/detail_token_cards.png` for visual placement.
- Animation: gentle floating coin and gold flare. For rotation use CSS perspective with front/edge/angle crossfade; no fabricated back face. Full 3D would need a proper model or extra angle images. Copy feedback live via clipboard API.

## Community — sunset flag
- `03_backgrounds/sunset.jpg` full width with dark-to-transparent navy left gradient. `04_objects/community_crowd_scene.jpg` can fill lower-right with faded edges. `fee_flag.png` and `02_characters/vitalik_back.png` on right; ETH glow on upper right, `cloud_overlay.png` if needed.
- Left: “Freedom Never Gets Old.” heading, orange brush underline, short description, four outline buttons X, Telegram, DEX Screener, Uniswap. The swap SVG is a generic swap symbol, not the exact Uniswap logo. Use official brand assets if needed. Add visible unofficial-project notice in footer.
- Animation: subtle flag warp via CSS transform, floating dust/ETH, layered sunset parallax. No continuous heavy canvas or autoplay video.

## Responsive implementation
- Use CSS grid, clamp() and absolute artwork layers on desktop, with sensible object-fit and no horizontal overflow. Reflow content vertically on mobile rather than scaling a screenshot. Prioritize readable live text and keyboard-accessible controls.
- Use locally hosted assets and relative paths for GitHub Pages, lazy-load below-fold images; preload hero and avoid high-cost filters. Use animation transforms/opacity; requestAnimationFrame or a scroll animation library can coordinate effects. Respect prefers-reduced-motion. Exact artwork placement needs browser screenshots to verify.
