---
name: check-legal-compliance
description: Legal must-haves checklist for websites and apps, covering privacy, terms, refund and cookie policies, consent, data minimization, third-party SDKs, dark patterns, hidden fees, reviews and claims, accessibility, business details, children's data, unsubscribe links, font and image licences, and data deletion. Used by the security-check skill. Use directly when the user asks to review only legal compliance, privacy, cookie consent or website must-haves.
---

# Website Legal Must-Haves

Summary: 20 must-haves: policies, consent, data collection, SDKs, dark patterns, fees, reviews, accessibility, business details, kids' data, unsubscribe, licences and deletion.

Finding prefix: `LEGAL`

If the user invoked this skill directly, follow the `app-security-check:security-check` skill with this check already selected. Don't review in the main conversation.

## Before you start

Establish these from the code and docs, and state them under STACK. They decide which items apply.

1. **Markets:** currencies, languages, phone and address formats, payment providers, company address. If unclear, assume India, and list the EU, UK and US rules as Can't verify.
2. **What it does:** sells online, runs a marketplace, takes subscriptions, sends marketing, hosts user content, or could attract children.
3. **What it collects:** list every form field, upload, cookie, storage key and SDK. Groups A, B and C all depend on this list.

If the project has no user-facing pages, return `Not applicable`.

## Where to look

- Pages, routes and footer links: `privacy`, `terms`, `refund`, `cancellation`, `shipping`, `cookie`, `contact`, `about`, `grievance`, `unsubscribe`, `delete-account`
- Forms and their request DTOs, entities and migrations; checkboxes with `checked` or `defaultChecked`
- Cookies and storage: `document.cookie`, `Set-Cookie`, `localStorage`, consent managers
- Third parties: `package.json`, `build.gradle`, `Podfile`, `<script src`, `iframe`, `gtag`, `fbq`, `clarity`, `hotjar`, tag managers, `AndroidManifest.xml` permissions, CSP allowlists
- Checkout, cart, pricing, countdown timers, stock counters, testimonials, ratings and seed data
- Styles and theme tokens, `<img`, `alt=`, `outline`, `tabindex`, `onClick` on non-buttons
- Mail templates, send services, preference and suppression tables; account deletion endpoints and jobs
- `@font-face`, `fonts/`, `assets/`, `public/`, licence and attribution files

## A. Policies and business details

| # | Check | Start at |
|---|---|---|
| A1 | A **privacy policy** exists, is linked from every page and every data form, and opens without signing in | High |
| A2 | The privacy policy matches the code: every collected field, purpose, SDK and recipient is named, with retention, user rights and a contact. Report each mismatch | High |
| A3 | **Terms of service** exist, are linked, and are accepted at signup or checkout by a clear action; the accepted version is recorded | Medium |
| A4 | **Refund** and cancellation policy exists when anything is sold, is visible before payment, and states conditions, time limits and method | High |
| A5 | **Cookie policy** lists each cookie or storage item with its purpose, owner and lifetime, and matches what the code sets | Medium |
| A6 | **Business details** are easy to find: legal name, registered address, email, phone, customer care, and for India the grievance officer's name and contact | High when selling, otherwise Medium |
| A7 | No placeholder or copied text in a policy: lorem ipsum, `[Company Name]`, another company's name, a broken link | High |

## B. Consent

| # | Check | Start at |
|---|---|---|
| B1 | **Cookie consent banner:** non-essential cookies and scripts load only AFTER consent. Check the loading order in code; a banner that only displays a message is a finding | High for EU or UK users, otherwise Medium |
| B2 | Reject is as easy as Accept, choices are per purpose, and the choice is saved and can be changed later | Medium |
| B3 | **Form consents:** boxes are not pre-ticked, marketing consent is separate from the terms, and the purpose is stated beside the form | High |
| B4 | The server stores proof of consent: who, when, what for and which text version | Medium |
| B5 | Withdrawing consent is as easy as giving it, and actually stops the processing | High |

## C. Data collection and third parties

| # | Check | Start at |
|---|---|---|
| C1 | **Data minimization:** every field and app permission has a use in the code. Name the ones that don't, such as date of birth, gender, contacts or precise location | Medium; High for ID documents, health, financial or location data |
| C2 | Optional fields are optional in the UI and in the API | Low |
| C3 | Stored data has a retention limit that a job or rule enforces | Medium |
| C4 | **Third-party SDK audit:** list each SDK, script, pixel and iframe with its purpose, the data it receives, and whether the policy names it. Report unused or undisclosed ones | Medium; High if it receives personal data undisclosed |
| C5 | Personal data isn't sent to analytics or ads through URLs, page titles, events or session replay without masking | High |

## D. Fair selling

| # | Check | Start at |
|---|---|---|
| D1 | **Dark patterns:** none of the 13 types in India's 2023 guidelines: false urgency, basket sneaking, confirm shaming, forced action, subscription trap, interface interference, bait and switch, drip pricing, disguised advertisement, nagging, trick question, SaaS billing, rogue malware | High |
| D2 | Countdown timers, "only 2 left" and "15 people viewing" come from real data, not constants, random numbers or timers that restart on reload | High |
| D3 | **Hidden fees:** the full price with taxes, delivery and platform fees shows before the final step, and the amount charged equals the amount shown | High |
| D4 | Cancelling a subscription is as easy as subscribing; renewals and trial-to-paid charges are disclosed before payment | High |
| D5 | **Fake reviews:** ratings and testimonials come from real records. Look for hard-coded names, stock photos, seed data shown live, and logic that hides low ratings | High |
| D6 | **Unsupported claims:** "No. 1", "guaranteed returns", "100% safe", user counts, awards and certification badges have a source in the project or docs. Quote each claim with its location | High for financial, health or safety claims, otherwise Medium |

## E. Accessibility

Measure against WCAG 2.2 level AA.

| # | Check | Start at |
|---|---|---|
| E1 | **Alt text:** informative images have meaningful `alt`, decorative ones have `alt=""`, and icon-only buttons have an accessible name | Medium |
| E2 | **Color contrast:** at least 4.5:1 for text, 3:1 for large text (24px, or 18.66px bold) and for control borders and icons. Give both colours and the approximate ratio | Medium |
| E3 | **Keyboard navigation:** everything works with Tab, Enter, Space and Esc; focus is visible, follows a sensible order and doesn't get trapped. Report `div` or `span` click handlers without a role and key handler, and `outline: none` with no replacement | Medium; High on login, checkout or consent |
| E4 | Inputs have labels, errors are announced and not shown by colour alone, and the page sets `lang` | Medium |

## F. Children, email, licences and deletion

| # | Check | Start at |
|---|---|---|
| F1 | **Age consent:** if children could use it, age is asked neutrally before collection, and verifiable parental consent is obtained below the age for that market (see the table below) | High |
| F2 | No tracking, behavioural monitoring or targeted ads for known children | High |
| F3 | An adults-only service (dating, trading, loans, gambling) enforces its age limit on the server, not only with a tick box in the UI | High |
| F4 | **Unsubscribe link** in every marketing email, working without signing in. Opt-outs are saved and checked before EVERY send | High |
| F5 | Bulk marketing mail sets `List-Unsubscribe` and `List-Unsubscribe-Post`, and shows the sender's identity and postal address | Medium |
| F6 | **Licensed fonts and images:** each font, image, icon set, video and sound has a licence or a recorded source. Flag stock watermarks, brand logos and font files with no licence | Medium |
| F7 | **Data deletion requests:** users can request deletion in the product or through a published contact, with identity checked | High |
| F8 | Deletion really removes or anonymises the data in tables, uploads, search indexes and third parties. A `deleted = true` flag alone is a finding, unless the policy explains what is kept and why | High |

## Legal reference

Last checked: 26 December 2026. Laws change, so name the rule in the finding and tell the user to confirm it with a lawyer.

| Topic | India | EU and UK | US |
|---|---|---|---|
| Privacy, consent, deletion | DPDP Act 2023 and DPDP Rules 2025. Main duties apply from mid-May 2027 | GDPR and UK GDPR; ePrivacy rules (PECR in the UK) for cookies | State laws such as CCPA/CPRA |
| Children | Under 18: verifiable parental consent; no tracking or targeted ads, with limited exemptions | Under 16, or as low as 13 by country; 13 in the UK | COPPA: under 13. Amended rule in force since 22 April 2026 |
| Selling and business details | Consumer Protection (E-Commerce) Rules 2020: legal name, addresses, customer care, grievance officer. Complaints acknowledged in 48 hours, resolved in one month | Consumer Rights Directive; UK consumer law | FTC Act |
| Dark patterns and fees | Dark Patterns Guidelines 2023. From 1 January 2027 the E-Commerce (Amendment) Rules 2026 add a yearly self-audit, a displayed compliance certificate, and a "prior price" (lowest in the last 30 days) on discounts | Unfair Commercial Practices Directive; Digital Services Act | FTC Act and state laws |
| Reviews | Consumer Protection Act 2019; IS 19000:2022 | Unfair Commercial Practices Directive | FTC rule on fake reviews, 16 CFR 465 |
| Accessibility | RPwD Act 2016 | European Accessibility Act; UK Equality Act | ADA |
| Email | Consent under the DPDP Act | ePrivacy rules and PECR | CAN-SPAM: opt-out within 10 business days |

Gmail and Yahoo also expect bulk senders to honour an unsubscribe within 2 days. That is a delivery rule, not a law.

## Rating notes

Use these meanings here, because the reviewer's defaults describe attacks:

| Severity | Meaning for this check |
|---|---|
| Critical | Serious harm to users happening now: charging without consent, selling or exposing sensitive or children's data undisclosed |
| High | A core duty in a market the project serves is missing, or users are misled about money, data or rights |
| Medium | The control exists but is incomplete, or affects some users |
| Low | Good practice, or a wording or placement improvement |

- **Fill the output fields this way.** Attack: who is harmed and the likely consequence, such as a complaint, regulator action, chargeback or store rejection. Reference: the law or WCAG criterion; add a CWE only if one fits.
- Skip the reviewer's "can an attacker reach this" test. Ask instead whether a real user would meet the problem.
- If a duty hasn't started yet, say "applies from <date>" and rate it one level lower.
- Never write "compliant" or "illegal". Say "control present" or "gap against <rule>". This is a code review, not legal advice.
- Policy text may live in a CMS, and licences in someone's email. If the code points there, use Can't verify and say what to ask for.
- Contrast worked out from code is `Likely` when a gradient, image, opacity or theme override is involved.
- Strictly necessary cookies (session, CSRF, cart, saved consent) don't need consent. Don't report them under B1.
- Transactional emails (receipts, OTPs, password resets) don't need an unsubscribe link, unless they carry marketing.
- Open source fonts such as those under the SIL OFL are fine. Google Fonts loaded from Google's servers belongs under C4 for EU users, not F6.
- In `PASSED` and `CAN'T VERIFY`, name the bold must-have, so the reader can tick off all 20.
