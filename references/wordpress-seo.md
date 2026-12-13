# WordPress SEO — complete playbook

## Golden setup
- **One** SEO plugin only: Rank Math **or** Yoast **or** AIOSEO. Two active
  SEO plugins = duplicate titles/meta/schema/canonicals (P0).
- Permalinks: `/%postname%/`. Never plain `?p=123` on a public site.
- Settings → Reading: "Discourage search engines" **unchecked** in prod;
  checked only on staging (and staging must be password/noindex protected).
- HTTPS everywhere, www/non-www unified, HSTS, PHP 8.2+, object cache
  (Redis) + page cache (LiteSpeed Cache / WP Rocket / host cache) + CDN.

## Index bloat control (the #1 WordPress disease)
Noindex or disable archives that add no search value:
author archives (single-author sites), date archives, tag archives with
thin content, attachment pages (redirect to parent/file), search results
(`/?s=`), paginated comment pages, WooCommerce filter/query URLs.
Keep category archives only with unique intro copy + real demand.

## Sitemaps
- Use the SEO plugin's sitemap index (`/sitemap_index.xml` Rank Math,
  `/sitemap_index.xml` Yoast); disable WP core sitemaps if duplicated.
- Sub-sitemaps per post type; exclude noindex/thin types; submit the
  index in Search Console; verify every sub-sitemap returns 200.

## Schema without duplication
Let the SEO plugin own Article/Product/FAQ/Breadcrumb/Organization.
Theme or page-builder schema on top = conflicts. Validate one product,
one post, one FAQ page in Rich Results Test after any plugin change.

## Performance (WordPress-specific)
- Page builders (Elementor/Divi) inflate DOM/CSS: enable their
  optimized DOM/CSS output, avoid builder on simple landing pages.
- Plugin diet: every plugin loading assets site-wide costs CWV.
  Asset-clean per page type (Perfmatters/Asset CleanUp or plugin settings).
- Images: WebP/AVIF conversion, correct sizes + `srcset`, lazy-load
  below fold, never lazy-load the LCP hero.
- Fonts: self-host + subset + preload the primary weight only.
- Heartbeat/admin-ajax throttling, database autoload cleanup,
  limit post revisions, disable XML-RPC if unused.

## WooCommerce
- Category pages are money pages: unique copy, internal links from guides.
- Product schema with real price/availability/reviews; variation URLs
  canonical to parent; filter facets (`?filter_`, `?orderby=`) blocked
  or canonicalized; out-of-stock keeps the URL alive with alternatives.
- Cart/checkout/account noindex; thank-you page excluded from analytics
  double-counting; breadcrumbs on every product.

## Multilingual WordPress
- WPML or Polylang (or multisite per language for scale); hreflang
  reciprocal + x-default; translated slugs, meta, schema `inLanguage`;
  one sitemap per language; never auto-redirect by IP.

## Security = SEO
- Remove generator/version exposure, limit login attempts, 2FA for
  admins, auto-updates for minor releases, tested backups.
  A hacked site with injected spam pages can lose the domain's trust
  for months — check Search Console → Security issues monthly.

## Migration / redesign on WordPress
- Full URL inventory before launch → 301 map → staging noindex →
  launch checklist: permalinks, sitemap resubmit, internal links,
  schema validation, CWV, 404 monitoring for 4 weeks.
