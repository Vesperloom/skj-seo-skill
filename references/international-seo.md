# International & multilingual SEO

## Structure decision
| Model | When | Example |
|---|---|---|
| ccTLD | Max local trust, big budget | example.de, example.ir |
| Subdirectory | Default choice, authority shared | example.com/de/ |
| Subdomain | Separate infra/teams | de.example.com |
| gTLD + hreflang | One brand, many languages | example.com + hreflang |

## hreflang rules (where most sites fail)
- Every version lists **all** versions including itself (reciprocal).
- Correct codes: language ISO 639-1 + optional region ISO 3166-1
  (`fa-IR`, `en-US`, `ar-EG`, `pt-BR`). `x-default` for the fallback.
- hreflang targets must be 200, indexable, canonical to themselves.
- Implement in `<head>`, HTTP header, or sitemap — one method, consistently.
- Never auto-redirect by IP/language; offer a dismissible banner instead.
  Googlebot mostly crawls from US IPs — forced redirects hide versions.

## Localization ≠ translation
- Keyword research **per market**: literal translations miss demand
  (e.g. "chatgpt free" vs «چت جی پی تی رایگان» vs "ChatGPT kostenlos").
- Localize currency, units, dates, examples, legal/trust signals,
  payment methods, support channels, and imagery.
- Native-level review for money pages; machine translation only as draft.
- Local link building and PR per market; a .de site needs German links.

## Technical checklist
- [ ] `lang` + `dir` correct per version (RTL for fa/ar/ur/he)
- [ ] Currency/price schema per market; shipping/returns localized
- [ ] Sitemap per language, submitted per Search Console property
- [ ] Internal links stay within the same language version
- [ ] Canonicals never cross languages
- [ ] Fonts cover the script (Vazirmatn fa, Cairo/IBM Plex Arabic ar)
