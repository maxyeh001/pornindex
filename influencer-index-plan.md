# Pornindex — Influencer index (separate, later)

Date: Dec 18, 2026. Tam: add influencers later on another index, take them too.

## Rule
Adult influencers only: people who publicly make adult content
(OnlyFans/Fansly/cam/adult creators). No mainstream influencers on a porn
index — that implies adult work they never did.

## Separate index
- Pornstar index stays pornographic actors (12,931 Wikidata names saved).
- Influencer index is its own list/page later, cross-linked, not mixed in.
- Names already in the pornstar list get flagged, not duplicated.

## Clean source: Wikidata occupations (open data)
- adult content creator: Q141119987
- OnlyFans model: Q132831288
- webcam model: Q1027930
- erotic photography model: Q3286043 (add if Tam wants models too)

First pull attempt Dec 18, 2026 6:48 PM PST: Wikidata rate-limited (429,
1 request/minute outage mode). Retry once after a longer wait; do not hammer.
Planned file: adult-influencers-wikidata.csv with rank, name, sitelinks,
occupations, already_in_pornstar_list, wikidata_url.

## Scale note
OnlyFans alone reports millions of creator accounts, so the long tail is
huge; Wikidata only covers notable creators. Grow later via verified
submissions and API-allowed sources, same quality rule as pornstars:
verify adult creator + real public page before adding. Link out to the
creator's own page; never host or scrape their paid content.
