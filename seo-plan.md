# Pornindex SEO plan — from Tam's SEO books

Date: Dec 18, 2026. Books in ~/workspace/seo-books/ (Art of SEO, SEO Workbook,
Product-Led SEO, Entity SEO, Ultimate Guide to Link Building, AI SEO For
Dummies, Generative Engine Optimization, Using Generative AI for SEO,
AI Strategy 2025, Optimizing Prompt Engineering) + playbook at
~/workspace/goals/girlfriend-asmr-music-site/hidden_files/seo-study-playbook.md.

## Honest starting point
The one-page JS test was NOT SEO friendly: noindex, model names were buttons
(not links/pages), all content loaded by JavaScript, no sitemap, no per-model
title/meta. Google had nothing to index.

## Done Dec 18, 2026 (local test)
1. Crawl/index first (Art of SEO): 1,147 static model pages in models/,
   one clear URL each (/models/name.html), homepage model chips are now real
   links, sitemap.xml (1,148 URLs) + robots.txt generated.
2. One topic/title/description per page (SEO Workbook): unique title
   "Name Videos — Pornindex", meta description, canonical, H1, breadcrumbs.
3. Internal linking: every model page links to 8 more models + homepage.
4. Structured data / entity signals (Entity SEO, GEO): WebSite + SearchAction
   schema on homepage, ProfilePage/Person schema on model pages, OpenGraph.
5. Adult labelling: meta rating=adult + RTA label on every page, so filters
   and Google SafeSearch classify it correctly.
6. Duplicate cleanup: Jordi El Niño Polla and Karma RX each appeared twice
   under spelling variants; index deduped 1,149 -> 1,147.
7. Outbound source links use rel=nofollow (we link out for users, we do not
   pass ranking credit to tube sites).

## NOT done yet — needed before Google
- Real domain: sitemap/canonicals use placeholder pornindex.example.
  Replace everywhere at launch, then remove noindex from the homepage.
- Thin-page risk: 1,147 templated pages can be crawled but not indexed
  (same lesson as mommy.girlfriendasmr.com: 2,121 in sitemap, 135 indexed).
  Enrich top-100 model pages first with real unique facts, submit in waves,
  watch Search Console indexed count before adding the future 10k.
- Age gate: the JS overlay must not hide page content from crawlers at
  launch; use RTA + a gate design that keeps text crawlable, plus proper
  age verification for the law where required.
- Content engine (Product-Led SEO + playbook rule 4): weekly blog/list pages
  ("Top 100 porn stars 2026" from our own ranked data), each linking to
  model pages; old posts link to new ones.
- Links (Ultimate Guide to Link Building): earn mentions with our own data
  (top-1,000 list, counts) — no bought/spam links, no link schemes.
- Measure: Search Console + analytics from day one; judge changes after
  weeks, not days. AI-answer visibility checks monthly (GEO book).
- Speed/mobile: static pages are already light; keep images lazy and
  thumbnails from source CDNs, test phone size before launch.

## Dec 19, 2026 — link-out model (analgalore-style)
Tam chose link-out over embeds: no player, no hosted videos/thumbnails.
Tiles (home search, 25 category pages with ?page=N, 1,148 model filmographies)
click through out.html?l=<source URL> (allowlist: Eporner/Pornhub/XVideos)
to watch on the source site. Sitemap: 1,174 URLs. Still needs real domain,
noindex removal at launch, DMCA/2257 pages, Search Console.
