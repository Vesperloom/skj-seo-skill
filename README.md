<div align="center">
<img src="assets/banner.png" width="100%" alt="SKJ SEO Skill — the elite SEO operating system for AI agents" />

# 🔥 SKJ SEO Skill

### The elite SEO operating system for AI agents

**One skill. Every platform. Every language. Every market.**

Technical audit · Keyword research · Search intent · SERP analysis · Content clusters ·
Schema · Core Web Vitals · E-E-A-T · WordPress · WooCommerce · Shopify · Next.js ·
International / hreflang · Local · Ecommerce · AI Search (GEO) · Search Console

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-3.0-blueviolet.svg)](SKILL.md)
[![Agent Skill](https://img.shields.io/badge/Agent-Skill-8A2BE2.svg)](SKILL.md)
[![Auditor](https://img.shields.io/badge/Auditor-Python%203%20·%20zero--deps-3776AB.svg)](scripts/seo_audit.py)
[![WordPress](https://img.shields.io/badge/WordPress-ready-21759B.svg)](references/wordpress-seo.md)
[![International](https://img.shields.io/badge/International-hreflang%20·%20RTL%20·%20multilingual-00b894.svg)](references/international-seo.md)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Stars](https://img.shields.io/github/stars/Vesperloom/skj-seo-skill?style=social)](../../stargazers)

### ⭐ If this skill ranks your site, star the repo — it helps other builders find it.

*Most SEO prompts give you tips. SKJ gives your AI agent a profession.*

</div>

---

## 🌍 Built for the whole world

| Dimension | Coverage |
|---|---|
| **Agents** | Claude Code · ChatGPT · Codex · Cursor · Windsurf · Gemini · any LLM |
| **Platforms** | WordPress · WooCommerce · Shopify · Next.js / React · Laravel · Django · Astro / Hugo · Wix · Squarespace · custom |
| **Languages** | English · فارسی (Persian-first depth) · العربية · Türkçe · Español · Deutsch · Français · Português · RTL & LTR |
| **Markets** | Local · national · international · multilingual · multi-location |
| **Businesses** | SaaS & AI tools · ecommerce · affiliate · publisher/news · local services · YMYL (finance/health/legal) · marketplaces |
| **Surfaces** | Google Search · AI Overviews · ChatGPT Search · Perplexity · Gemini · Discover · local pack · shopping · video |

## ⚔️ Why SKJ beats generic SEO prompts

| | Generic prompt / checklist | 🔥 SKJ SEO Skill |
|---|---|---|
| Diagnosis | Guesses from memory | **Fetches the live site** — probes every sitemap URL, reads robots/canonical/schema |
| Keywords | A list of words | **Intent-mapped clusters** → one URL, one page type, one priority |
| Content | "Write quality content" | **SERP-first briefs** that match the winning format, then beat it |
| Platform | One-size-fits-all | **Detects the stack** (WordPress, Shopify, Next.js…) and applies its playbook |
| Language | English-only thinking | **Per-market research**, hreflang, RTL, Finglish, local trust signals |
| AI Search | Ignored | **GEO chapter** — get cited by ChatGPT, Perplexity & AI Overviews |
| Output | Advice | **Shipped fixes** — sitemaps, robots, meta sets, schema, landing pages |
| Ethics | Whatever works | **White-hat only** — refuses cloaking, fake reviews, spam links |
| Proof | Claims | **Bundled auditor script** + real example audit in this repo |

## ⚡ Quick start

```bash
npx skills add Vesperloom/skj-seo-skill
```

### 1 · Give the skill to your agent (30 seconds)

| Agent | How |
|---|---|
| **Claude Code / Agent Skills** | Copy this folder to `~/.claude/skills/skj-seo/` |
| **ChatGPT / Claude / Gemini** | Paste [`SKILL.md`](SKILL.md) into the chat or project instructions |
| **Cursor / Windsurf** | Add `SKILL.md` as a rule (`.cursor/rules/skj-seo.mdc`) |
| **Codex / AGENTS.md** | Inline or reference `SKILL.md` from your `AGENTS.md` |
| **Any LLM** | System prompt = contents of `SKILL.md` |

Then ask, in any language:

> 🇬🇧 "Audit example.com with the SKJ SEO Skill. P0 fixes first, then the 90-day roadmap."
> 🇮🇷 «با SKJ SEO Skill سایت onlinegpt.ir رو آدیت کن و نقشه راه ۹۰ روزه بده»
> 🇸🇦 "راجع موقعي باستخدام SKJ SEO Skill وأعطني أهم الإصلاحات أولاً"

### 2 · Or run the built-in auditor — zero dependencies

```bash
git clone https://github.com/Vesperloom/skj-seo-skill.git
cd skj-seo-skill
python3 scripts/seo_audit.py https://your-site.com
python3 scripts/seo_audit.py https://your-site.com --json > audit.json
```

It detects your platform (WordPress/WooCommerce/Shopify/Next.js…), expands
sitemap indexes, and probes **every listed URL** — catching the silent
killer most checkers miss: a sitemap full of 404s. Real output:

```text
=== SKJ SEO Audit: https://onlinegpt.ir/  |  Score: 33/100 ===

Platform: custom/unknown
Title: مودی‌تور AI | چت هوشمند فارسی با Grok، GPT و Gemini
H1: ['هوش مصنوعی،']  |  Words: 2089  |  HTML: 203 KB  |  Fetch: 2.26s
Schema: ['WebApplication']  |  Internal links: 37

[P0] (indexation) Sitemap URL returns 404: https://onlinegpt.ir/pricing/
[P0] (indexation) Sitemap URL returns 404: https://onlinegpt.ir/chatgpt-plus/
... (6 more dead sitemap URLs)
[P1] (performance) Cache-Control: no-store on a public page
[P1] (performance) Tailwind Play CDN in production
[P2] (social) Missing og:image
```

## 🧠 What's inside

```text
skj-seo-skill/
├── SKILL.md                        # 28 chapters — the skill itself
├── scripts/seo_audit.py            # live auditor, Python stdlib only
├── references/
│   ├── wordpress-seo.md            # WordPress + WooCommerce playbook
│   ├── international-seo.md        # hreflang, multilingual, RTL
│   ├── platforms.md                # Shopify, Next.js, Laravel, marketplaces…
│   ├── persian-seo.md              # Iranian search behavior, deep dive
│   └── schema-cookbook.md          # copy-paste JSON-LD for every page type
├── templates/                      # audit report · page brief · keyword map
└── examples/onlinegpt-audit.md     # a real audit, end to end
```

**The 28 chapters:** intake → technical audit → keyword research → SERP
analysis → on-page → content clusters → off-page → local/ecommerce →
AI Search (GEO) → Search Console → migrations → deliverables → execution
loop → quick wins → topical authority → pruning → link audit → SXO →
algorithm playbook → reporting → **WordPress** → **every platform** →
**international** → industries → SERP features → log files → accessibility.

## 📐 The SKJ scoring rubric (/100)

| Area | Points |
|---|---:|
| Indexation & technical health | 25 |
| On-page & intent match | 20 |
| Content depth & E-E-A-T | 20 |
| Architecture & internal linking | 10 |
| Performance & Core Web Vitals | 10 |
| Authority & links | 10 |
| AI Search (GEO) readiness | 5 |

Every finding is **P0** (blocking indexation/revenue), **P1** (hurting
rankings) or **P2** (polish) — always fix in that order.

## 🗺️ The 90-day playbook it generates

- **Weeks 1–2 · Technical** — sitemap/robots/canonicals, speed, schema, trust pages
- **Weeks 3–6 · Money pages** — one landing page per commercial keyword cluster
- **Weeks 7–12 · Authority** — content clusters, internal linking, earned links, GEO

## ❓ FAQ

**Does it work for WordPress?** Yes — dedicated chapter + reference:
one-SEO-plugin rule, index-bloat control, WooCommerce, builder performance,
multilingual WPML/Polylang, security-as-SEO. The auditor even detects
duplicate SEO plugins and plugin bloat automatically.

**Is it English-only?** No. The skill is written in English for maximum
agent compatibility, with per-market research rules and a Persian-first
deep dive. Ask your agent in any language; it answers in yours.

**Will it do black-hat SEO?** No — by design. It refuses cloaking, doorway
pages, fake reviews and spam links, and offers the white-hat equivalent.

**Do I need paid tools?** No. The auditor is free and dependency-free;
Search Console + the skill cover the full workflow.

## 🤝 Contributing

New market playbooks, schema types, auditor checks and SERP patterns are
welcome — evidence-based and white-hat only. See [CONTRIBUTING.md](CONTRIBUTING.md).

## 📄 License

MIT — use it, fork it, ship it, rank with it. Attribution appreciated.

<div align="center">

### ⭐ Star this repo if SKJ helped you rank — and share it with a builder who needs it.

**SKJ SEO Skill** — built for agents that ship rankings, not advice. 🚀

</div>
