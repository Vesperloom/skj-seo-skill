# Platform playbooks (beyond WordPress)

## Shopify
- Duplicate URLs (`/collections/x/products/y`) canonical to `/products/y`.
- Tag/filter URLs controlled; blog under `/blogs/`; sitemap auto —
  verify product/collection inclusion; schema via theme must not
  duplicate app schema. Speed: app diet, theme sections audit.

## Next.js / React / Vue (JS frameworks)
- SSR or SSG for every indexable route; metadata API per route
  (title/description/canonical/OG); dynamic sitemap + robots routes;
  `next/image` sizing; JSON-LD server-rendered; no content behind
  client-only fetches for money pages; hydration cost = INP budget.

## Laravel / Django / Rails / custom PHP
- Named routes with clean slugs; server-side meta/schema partials;
  sitemap generated from the DB (chunked >50k URLs); cache full pages
  for guests; queue image processing; log 404s and search queries.

## Static (Astro/Hugo/Jekyll) & landing builders
- Build-time sitemap/robots/schema; image pipeline at build;
  redirects file versioned in git; perfect CWV is achievable — demand it.

## Marketplaces & large catalogs (100k+ URLs)
- Crawl-budget management: sitemap segmentation by type/freshness,
  internal search noindex, facet strategy (index only proven combos),
  pagination with self-canonicals, log-file analysis monthly,
  orphan detection, template-level fixes over page-level edits.

## Publishers / news
- NewsArticle schema, Google News/Discover readiness: large images
  (`max-image-preview:large`), author pages, fast LCP, honest dates,
  topical sections with hub pages, evergreen refresh cycle.

## Local & multi-location
- One landing page per location with unique local content, LocalBusiness
  schema per location, GBP per location, review velocity, NAP parity.

## Video / YouTube / app
- VideoObject schema + transcripts; YouTube: title/retention/thumbnail
  CTR system; ASO: store title/subtitle keywords, screenshots as
  conversion assets, rating velocity.
