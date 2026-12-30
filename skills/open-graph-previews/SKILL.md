---
name: open-graph-previews
description: >-
  Add or audit Open Graph and social cards for new web projects, rebrands and public pages. Use for “prévia do link”, WhatsApp, Slack, LinkedIn, Discord, Twitter/X cards, missing images, stale previews and metadata visible to crawlers.
---

# Make public links recognizable when shared

## Define what can be shared

Inventory public routes, locales, canonical URL helpers, brand assets and
server-rendered head output. Decide which URLs are public destinations.
Build absolute HTTPS URLs from a trusted production origin, including the
deployment prefix. Preserve meaningful public identifiers. Strip tracking,
invitation codes, session parameters and fragments. Do not derive origins
from untrusted Host headers. For multi-brand systems scope metadata and cache
keys by validated host, locale and resource.

Keep account, setup, admin, token and private pages generic or omit previews.
Never reveal identities, tenant records or access links in titles, images,
alt text, caches or canonical URLs. Enforce authorization separately.
Never send private URLs to external debuggers. An internal-only product
needs a privacy check and an explicit decision about public branding.

## Build a card and a single metadata owner

- Reuse approved logos and art. When a logo is missing, follow `brand-favicon`
  and `logo-construction` before finalizing the brand. Make a dedicated wide
  composition with one recognizable subject and a short readable title if
  useful. Center important content, preview square and wide crops at phone
  size, and check contrast. Use licensed assets and synthetic data.
- Default to a 1200 × 630 PNG or JPEG in sRGB. Compress with local project
  tools and check actual byte size; aim below 1 MB when quality allows.
  Never upscale the favicon into the preview. Use stable, public, versioned
  URLs without temporary signatures. For dynamic images bound text length,
  escape inputs, use approved local resources and provide a static fallback.
- Emit tags in the **initial HTML head** via SSR, prerendering or static HTML.
  Client-only mutations miss many crawlers. Use the framework's existing
  metadata API. Merge site defaults with page-specific values exactly once;
  check file-based overrides and nested layouts. Escape every dynamic value.
  Localize the copy and choose a type appropriate to the content.

Example for a public homepage; replace every example value before shipping:

```html
<title>Harbor Guide</title>
<meta name="description" content="Find ferry schedules and accessible docks.">
<link rel="canonical" href="https://example.org/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Harbor Guide">
<meta property="og:locale" content="en_US">
<meta property="og:title" content="Harbor Guide">
<meta property="og:description" content="Find ferry schedules and accessible docks.">
<meta property="og:url" content="https://example.org/">
<meta property="og:image" content="https://example.org/harbor-v2.jpg">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Ferry approaching the accessible dock at sunset.">
<meta name="twitter:card" content="summary_large_image">
```

Reuse Open Graph fallback fields where supported. Set `twitter:title`,
`twitter:description`, `twitter:image` and `twitter:image:alt` when needed;
derive them from the same data. Only include verified social handles.

## Verify before claiming success

1. Fetch the built homepage, a public detail page and a restricted case
   without JavaScript or cookies. Parse the head, assert expected values,
   unique singleton tags, canonical agreement and correct localization.
   Check that private data never appears. Exercise missing content and 404s.
2. GET each image as a public visitor. Check redirect chain, final status,
   MIME, decoded format, dimensions, bytes and visible crop. Confirm the
   server did not return a login, bot challenge or SPA fallback.
3. After an authorized deployment, repeat on the public origin. Investigate
   robots rules, CDN and access policy if platforms cannot fetch the card.
   Preserve security controls. Version changed images and refresh the public
   page cache where authorized. External apps can retain their own caches.
4. Add a regression test. Report URLs, evidence and limits separately for
   local HTML, deployed responses and actual platform previews. Never claim a
   WhatsApp preview was observed based only on tags or a browser screenshot.
