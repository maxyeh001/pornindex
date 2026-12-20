# Pornindex — 50k more pornstars: source plan

Date: Dec 18, 2026

## What we already have
- Wikidata (open data): 12,931 named pornographic actors saved.
  - Top 1,000 combined list: being checked on Eporner.
  - Future list: ranks 1,001–11,000 (10,000 names).
  - Remaining after that: 1,931 names.
- So Wikidata alone cannot give 50,000 more. It only has about 13.4k total.

## Big databases that exist (counts from Dec 18, 2026 web check)
- IAFD: about 230,160 performers and directors, 862,387 titles.
- Babepedia: about 177,102 profiles; about 24,077 tagged porn stars;
  porn-star ranking about 17,828 names. Rest are models/influencers/actresses.

## Why not just take 50k names from those sites
- Bulk-scraping their performer database rebuilds their catalog on Pornindex.
- Lists include aliases/duplicates, directors, mainstream names, dead pages,
  and many people with no streamable videos.
- No permission/API = block and takedown risk, same as Indexxx.

## Clean routes to 50k, in order
1. Expand Wikidata occupations (open data): adult/erotic models, cam models,
   and other adult-creator occupations beyond "pornographic actor".
2. Check metadata APIs with real terms (e.g. ThePornDB / StashDB / FansDB):
   use only if their API terms allow a public index site.
3. Ask IAFD / Babepedia for permission or a data feed. Draft the email first,
   Tam approves before sending.
4. Grow our own discovery: mine candidate names from Eporner video
   titles/keywords via its API, then verify each name has videos before adding.
5. User submissions + Tam-picked models, verified the same way.

## Quality rule for every batch
Name is added only after: not a duplicate/alias we already have, not a
mainstream/non-performer name, and Eporner search shows real videos.
Pornhub/XVideos stay as outbound search links per model.
