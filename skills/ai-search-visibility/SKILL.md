---
name: ai-search-visibility
description: >-
  Measure sampled brand mentions and cited sources in AI search answers. Use
  for AI Overviews, ChatGPT Search, or other answer surfaces when checking
  unbranded discovery, attribution, or provider-specific eligibility.
---

# AI search visibility

Define the discovery question the audience would ask before knowing the
brand. Treat the results as sampled observations, not rank, stable market
share, or a promise of future citations.

## Establish eligibility separately

Read the current documentation for each requested surface. Google's
[AI features guidance](https://developers.google.com/search/docs/appearance/ai-features)
ties supporting links to indexing and eligibility for a Search snippet.
[OpenAI's crawler documentation](https://platform.openai.com/docs/bots)
distinguishes OAI-SearchBot for search, GPTBot for training-related crawling,
and ChatGPT-User for user-initiated visits. These controls have different
purposes; verify the site's intended policy before proposing a change. Use
`technical-seo` to investigate access and indexing. Eligibility does not
guarantee selection and there is no generic submission across providers.

## Build a repeatable sample

1. Freeze a small panel of natural questions from category, problem,
   comparison, and price intents relevant to the product. Keep unbranded
   prompts free of brand hints. Add own-brand questions as a separate control
   for identification and attribution, not as discovery evidence.
2. Specify the surface and search mode, language, locale, dates and number of
   repeats. Use fresh sessions and comparable settings where possible. Record
   personalization, changed settings, and unavailable surfaces; stay within
   access terms. Use public or synthetic inputs only.
3. For each attempt, record exact prompt, date, platform and mode, language
   and locale, whether an answer appeared, whether it mentioned the product,
   and the cited URLs. Separate a mention from a first-party citation or a
   third-party source. Open authorized public citations to check whether
   they support the claim. Distinguish no answer or no search feature from a
   measurement failure.
4. Summarize per surface and wave: planned, valid runs, no answer, missing
   runs, mentions and first-party citations, each with its denominator.
   Keep branded results separate, compare like-for-like repeats, and report
   variance, factual errors and coverage limits. A citation is not a visit;
   report referrals separately if authorized data exists.

Recommend changes tied to evidence: a false price may call for a clearer
dated source, and inaccessible content warrants a crawl investigation.
Avoid changes solely aimed at a single sampled response.

**Synthetic check:** Three comparable unbranded runs: one answer mentions the
product but cites a third party, one has no AI answer, and one attempt fails
to load. Report two valid runs of three planned, one mention of two valid
runs, zero first-party citations of two, and one failed measurement. A fourth
run with a branded prompt is a separate control. These are example counts,
not live platform observations.
