# Persian / Iranian SEO — field notes

## How Iranians actually search
- Colloquial beats formal: «چت جی پی تی» > «گفتگو با مدل زبانی».
- Magic modifiers, in rough order of commercial power:
  رایگان، بدون فیلترشکن، بدون ثبت‌نام، آنلاین، فارسی، ارزان، قیمت،
  خرید، بهترین، آموزش، دانلود، نسخه جدید، جایگزین، مقایسه.
- Finglish is real demand: `chatgpt`, `vpn`, `danlod` — cover it in
  titles/alt/FAQ where natural, never as stuffing.
- Spelling variants to cover across a cluster (not all on one page):
  نیم‌فاصله («چت‌بات») vs spaced («چت بات») vs joined («چتبات»);
  «هوش مصنوعی» vs «هوش‌مصنوعی»; Arabic ي/ك typed on some keyboards.
- Question forms: چطور، چگونه، چرا، چیست، از کجا — PAA gold.

## Market realities
- Mobile-first, often mid-range Android on variable networks:
  page weight and LCP are ranking *and* revenue issues.
- Trust signals that convert: نماد اعتماد الکترونیکی, درگاه پرداخت
  شناخته‌شده, شماره تماس پاسخگو, آدرس واقعی, قیمت شفاف به تومان,
  پشتیبانی تلگرامی فعال.
- Distribution channels with real reach: Telegram, Instagram, Aparat,
  YouTube, Rubika/Eitaa for some audiences. A launch post in the right
  Telegram channel can outrank weeks of link building for brand search.
- Payment friction kills conversion: card-to-card and local gateways
  beat "pay in dollars" — say so on the landing page («پرداخت تومانی»).
- Sanctions-aware copy: «بدون نیاز به کارت بین‌المللی»,
  «بدون تحریم‌شکن» are genuine differentiators, not fluff — if true.

## Persian on-page quality bar
- Correct نیم‌فاصله, «گیومهٔ فارسی», ٪ and Persian digits where natural.
- One term per concept across the site (چت‌بات everywhere, not three forms).
- Titles: keyword first, modifier second, brand last, ≤60 chars visible.
- Slugs in English (`/chatgpt-farsi/`), headings and body in Persian.
- Vazirmatn (subset, woff2, self-hosted) is the safe default font;
  `dir="rtl" lang="fa"` on `<html>`, logical CSS properties throughout.

## Keyword cluster example (AI chat SaaS)
| Cluster | Intent | Page |
|---|---|---|
| چت جی پی تی فارسی رایگان بدون فیلترشکن | transactional | `/chatgpt/` |
| چت با هوش مصنوعی | commercial | `/` (home) |
| هوش مصنوعی برای برنامه‌نویسی | commercial | `/ai-coding/` |
| بهترین هوش مصنوعی رایگان ۱۴۰۵ | commercial | `/blog/best-free-ai/` |
| پرامپت آماده فارسی | informational | `/blog/persian-prompts/` |
| قیمت اشتراک چت جی پی تی پلاس | transactional | `/pricing/` |
