# Example audit — onlinegpt.ir (real, 2026-12-13)

Produced with `python3 scripts/seo_audit.py https://onlinegpt.ir`
plus manual SERP review. Condensed.

**Score: 33/100** — strong product, invisible site.

## P0
- Sitemap lists 8 URLs (`/pricing/`, `/chatgpt-plus/`, `/claude-pro/`,
  `/gemini-advanced/`, `/faq/`, `/blog/`, `/about/`, `/contact/`) — **all 404**.
  Google is being sent to dead pages; only the homepage can rank.

## P1
- Homepage fetch 3.4s; HTML 203 KB; `Cache-Control: no-store`;
  Tailwind Play CDN in production (render-blocking).
- Title «مودی‌تور AI | چت هوشمند فارسی…» misses the head queries
  («چت جی پی تی رایگان»، «بدون فیلترشکن») that competitors lead with.
- H1 «هوش مصنوعی، به زبان شما» carries no keyword.

## P2
- No og:image; brand/domain mismatch (onlinegpt.ir vs مودی‌تور AI)
  weakens entity clarity.

## Fix order
1. Sitemap → only live URLs today; build the 8 promised pages this month.
2. Retitle: «چت جی پی تی فارسی رایگان و بدون فیلترشکن | مودی‌تور AI».
3. Compile Tailwind, enable caching/CDN, og:image.
4. Landing pages per model + use-case; internal links from owned assets.
5. Search Console + Bing verification, request indexing, weekly query review.
