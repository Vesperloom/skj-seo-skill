# Contributing to SKJ SEO Skill

Thanks for making agents better at SEO. Ground rules:

1. **Evidence-based only.** Every rule must be testable against a live
   site or an official source (Google Search Central, schema.org,
   web.dev). No folklore, no "I heard ranking factor X".
2. **White-hat only.** PRs adding cloaking, link schemes, fake-review
   tactics or spam automation will be closed.
3. **Keep SKILL.md executable.** Instructions must tell the agent what to
   *do*, in what order, with what output. Vague advice belongs nowhere.
4. **Test the auditor.** Changes to `scripts/seo_audit.py` must run on
   Python 3.9+ stdlib only and be verified against a real site; paste
   the output in your PR.
5. **Persian quality.** Persian examples need correct نیم‌فاصله and
   natural phrasing.

## Ideas especially welcome
- New market playbooks (Arabic, Turkish, …) under `references/`
- Schema types with real rich-result evidence
- Auditor checks: redirect chains, hreflang validation, CWV via PSI API
- SERP-feature playbooks (video, shopping, local pack)
