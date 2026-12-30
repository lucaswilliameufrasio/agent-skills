---
name: brand-favicon
description: >-
  Ship or fix a logo-based favicon for new sites, web apps, browser games and rebrands. Use for “ícone da aba”, “usar a logo como favicon”, template icons, touch icons and missing marks. Pair with open-graph-previews.
---

# Use the product logo in browser tabs

## Find the source

Inspect the brand manual, approved artwork, navigation, public assets, app
manifest, metadata conventions and actual HTML. Identify the production base
path, supported browsers and light/dark contexts. Check for framework defaults,
duplicate declarations and root icons served by a parent site. Preserve
unrelated assets. For multiple brands, map each hostname to approved assets
and test at least two hosts for cache isolation.

1. **Approved symbol:** reuse it. Prefer the small-size variant in the manual.
   Never stretch a horizontal wordmark into a square. Preserve proportions,
   clear space, palette and ownership. Keep the editable master intact.
2. **Wordmark only or illegible symbol:** request approval for a simplified
   derivative when the manual lacks one. Show it alongside the original at
   actual size. Never silently substitute initials or a stock glyph.
3. **No mark:** create the logo first with `logo-construction`. Confirm name,
   audience, smallest surface, backgrounds, constraints and intended usage.
   Use original vector geometry, present directions and get the choice unless
   delegated. Include the sharing card in the brief. If the skill is absent,
   follow that same brief and approval flow. Keep unrelated work moving while
   waiting. A starter icon cannot count as a finished brand.

## Produce and wire the files

- Work on a copy. Center the silhouette optically in a square viewBox. Inspect
  trusted SVGs for scripts, event handlers, remote resources, fonts, embedded
  rasters and editor metadata. Use self-contained paths. Remove redundant
  data with existing tools, retaining viewBox, masks, IDs referenced by the
  art, fill rules and theme behavior. Compare raster output before and after.
  Never send private artwork to external optimizers.
- Prefer a small SVG when the artwork allows it. For raster originals use the
  highest quality authorized source, preserve pixel art with integer scaling,
  optimize losslessly and avoid inventing detail. Measure bytes and report the
  tradeoff if a larger file is visually necessary.
- Provide a 32px PNG fallback or multi-resolution ICO (16/32/48) for the
  browser matrix. Provide a 180px opaque PNG for Apple touch when relevant.
  For an existing PWA, check its manifest and 192/512 icons and test maskable
  artwork separately. Never claim maskable support without testing the crop.
- Use the framework's metadata owner and asset helpers. Example for a root site:

```html
<link rel="icon" type="image/png" sizes="32x32" href="/icon-32.png">
<link rel="icon" type="image/svg+xml" sizes="any" href="/icon.svg">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
```

Only emit links for shipped files. Resolve nested paths and CDN prefixes.
Avoid competing framework-generated icons. When replacing cached artwork,
version the URL, check service-worker caches and keep any required root
fallback consistent. Do not remove files unrelated to the request.

## Prove delivery

Inspect the production build at the homepage and a deep link. Resolve each
declared icon from the document URL. GET without cookies; confirm success,
image MIME, decoded format, dimensions and byte count. An HTML fallback with
status 200 fails. Inspect actual 16px and 32px renders against light and dark
tabs for clipped edges, disappearing counters and contrast. Check a fresh
profile and the upgrade path. Add a regression check for broken links and
starter assets. Report source, variants, sizes, checks and untested surfaces.
Use `open-graph-previews` for the separate wide sharing image.
