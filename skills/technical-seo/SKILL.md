---
name: technical-seo
description: >-
  Audit public URL discovery, crawler access, rendering, canonicalization and
  indexing. Use for robots.txt, sitemaps, redirects, missing search pages, or
  differences between raw and rendered HTML.
---

# Technical SEO

Start with the intended outcome by URL family: preferred and indexable,
duplicate or moved, public but excluded, removed, or private. Sample a normal
page and relevant boundary cases such as parameters, localization, redirects,
missing records, and pages behind shared templates. Record the engine, URL,
date, and environment on every observation.

## Diagnose in order

| Layer | Evidence to collect | What it establishes |
| --- | --- | --- |
| Discovery | Crawlable internal links and sitemap membership | How the engine could find the URL; submission is not indexing |
| Access | HTTP GET redirect chain, final status and headers; robots.txt for the target origin and crawler; CDN/WAF, auth, and applicable logs | Whether the request works from the observed vantage point; a spoofed user agent is not an actual crawler visit |
| Rendering | Raw versus rendered main text, title, links, robots directives and canonical; failed resource requests | What the client can render; a local browser is not the engine's renderer |
| Indexing | Meta robots and HTTP header, canonical target, duplicate and soft-404 signals; authorized URL inspection for indexed state and engine-selected canonical | Eligibility signals and, where available, the engine's recorded decision and date |
| Search appearance | Query/page impressions, clicks, or dated result observations by locale and device | Observed visibility or position for that scope; absence alone does not diagnose indexing |

Check both origin behavior and the delivered edge response where authorized.
Prefer consistent signals: link to preferred URLs, list intended indexable
URLs in the sitemap, and use redirects or canonical hints for equivalent
versions. A declared canonical is not an engine's decision. For Google, a
blocked crawler cannot read a page's noindex; robots.txt is neither a reliable
removal mechanism nor private access control. Protect private content with
access controls. Don't broaden allow rules or remove exclusions without
confirming the intended visibility.

Consult official engine docs for the target behavior: Google's
[technical requirements](https://developers.google.com/search/docs/essentials/technical),
[noindex guidance](https://developers.google.com/search/docs/crawling-indexing/block-indexing),
[canonical signals](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls),
and [JavaScript SEO](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics),
or [Bing Webmaster Guidelines](https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a).

## Report and verify

For each affected family, report intended outcome, earliest demonstrated
blocker, evidence, smallest fix and follow-up check. Test representative
positive and negative routes locally before or after changes as appropriate.
Live inspection tools and logs require authorized access; mark indexing
unknown when missing. Separate a live eligibility test from the engine's
stored indexed result. Verification of engine adoption requires a later
observation; a green local check cannot establish it.

**Synthetic check:** `/guide` returns 200 and is in the sitemap, but its
response declares noindex and robots.txt blocks the target crawler. For an
intended public indexable guide, both rules need review. The crawler cannot
observe the header while blocked, and the sample shows neither current
indexing nor ranking. Assess distinct page value and which search intent
each URL should answer separately from technical eligibility.
