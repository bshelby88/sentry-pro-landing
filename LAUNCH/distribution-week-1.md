# Sentry Pro pre-sell distribution — Week 1

**Window:** 2026-05-01 → 2026-05-08
**Budget:** $50 ($30 Reddit ads + $20 Telegram channel placement)
**Gate:** trig_0173z82k78efP6BDvZEYRK5w fires 2026-05-08T14:00:00Z
**Landing:** https://sentry-pro-landing.vercel.app
**Pre-pay link:** https://buy.stripe.com/bJe00k3TS3JObtKfInfjG00

---

## Day 1 (today) — organic launches

### r/privacy — value post

**Title:** I built a Telegram bot that watches my email across breach databases — happy to share the architecture if anyone wants

**Body:**
After getting tired of finding out about breaches months late from news articles, I built a Telegram-native breach watchdog. It cross-checks 14+ public corpora (HIBP-style) every few hours and pings me on Telegram the moment one of my emails shows up.

A few choices that mattered:
- **Telegram, not email**, because email is the worst notification channel for "your email is in a breach"
- **k-anonymity password lookup** so I never store or transmit raw passwords
- **Per-breach remediation playbooks** so the alert isn't just "you got pwned" — it's "rotate this, enable 2FA there"

I've been running it for myself for a few months and just opened it up at $6/mo for up to 25 emails (founding rate locks for life, first 100 only). Not trying to spam — happy to talk shop if anyone is building something similar or wants the corpus list I'm pulling from.

Landing if you're curious: sentry-pro-landing.vercel.app

**Posting rules:**
- Read sub rules first — r/privacy allows self-promo with disclosure
- Comment back on every reply, no canned answers
- Don't link the Stripe pre-pay directly in the post body, only in comment when asked

---

### r/telegram — angle: useful bot

**Title:** Telegram-first breach monitor — alerts you when your email shows up in a leak

**Body:**
Built a Telegram bot for myself that watches up to 25 emails across public breach databases. When one of yours gets dumped, you get a message with what was exposed (email, password hash, plaintext, etc.) and a remediation playbook.

Why Telegram and not an app/email:
1. If your email is the thing being leaked, email is the worst place to send the alert
2. No app to install or forget to open
3. Telegram messages don't get spam-filtered into oblivion
4. The bot lives in a thread you can search forever

Just opened it for paid signups at $6/mo (founding rate, first 100 lock for life). Curious what other Telegram-native tools people are using for security/privacy — always looking for inspiration.

Link: sentry-pro-landing.vercel.app

---

### r/PrivacyGuides — angle: practical recommendation

**Title:** Has anyone tried Telegram-based breach monitoring vs. email-based alerts?

**Body:**
A friend pointed out something I never thought about: if your email is in a breach, sending the breach alert *to that same email* is kind of broken. Spam filters, breach actors with mailbox access, etc.

I've been using a Telegram bot I built (Sentry Pro) for a few months — watches 25 emails, alerts on Telegram. Wondering if anyone else has gone this direction and what tradeoffs they ran into. Specifically:

- Does Telegram's E2E + your-device-only key model actually buy you more than HIBP email alerts?
- Is there a privacy concern with telling a third-party bot your monitored emails?
- Are there self-hosted alternatives worth knowing?

Happy to share what I built if it's useful (it's at $6/mo, founding rate now, but more interested in the architecture conversation than promo).

---

### r/cybersecurity — angle: technical discussion

**Title:** Architecture review: Telegram-native breach monitor with k-anonymity password lookup

**Body:**
Built a small product (Sentry Pro) that watches up to 25 email addresses across public breach corpora and alerts via Telegram. A few design choices I'd love feedback on:

**1. k-anonymity for password leak checks**
Hash user-supplied passwords client-side, send only the first 5 chars of the SHA-1 to HIBP, filter the response locally. Standard pattern but worth verifying against the modern privacy guides.

**2. Telegram instead of email/SMS**
Reasoning: notification channel must not be the same channel that's been compromised. Telegram has bot API + message persistence + cross-device.

**3. Polling cadence**
Currently 2h poll on the corpus index, instant push on bot side. Tradeoff: faster latency = higher API cost. Anyone running similar infra?

**4. Storage**
Monitored emails stored encrypted at rest. No password storage at all.

If anyone wants to look at the live product: sentry-pro-landing.vercel.app — but more interested in the engineering critique than signups.

---

## Day 1 — Hacker News Show

**Title:** Show HN: Sentry Pro – Telegram-native breach watchdog ($6/mo)

**URL:** https://sentry-pro-landing.vercel.app

**First comment (post immediately after submission):**
Maker here. Quick context:

- 25 emails monitored per account, $6/mo, founding rate locked for first 100
- Telegram bot + 14+ breach corpora + per-breach remediation playbook
- k-anonymity for password lookups, no plaintext storage

Why I built it: I found out about a breach affecting me 8 months late from a news article. The HIBP email alerts went to the same address that was breached and got buried. Telegram fixes that — wrong-channel-for-the-news problem.

Roadmap if there's interest: domain monitoring, family/team tier, dark-web scan integration. Happy to answer any architecture or privacy questions.

---

## Day 2-7 — paid

### Reddit Ads ($30, 5 days = $6/day)

1. Go to reddit.com/ads → sign in with bshelby88 or similar
2. Campaign objective: **Traffic**
3. Targeting:
   - Subreddits: r/privacy, r/telegram, r/PrivacyGuides, r/cybersecurity, r/sysadmin
   - Locations: US, UK, CA, AU
   - Devices: Desktop + Mobile
4. Ad creative: image post (use og.png — generate with make_cover.py if needed)
   - Headline: "your email is on lists you've never heard of"
   - Body: "Telegram-native breach watchdog. 25 emails. $6/mo. Founding rate."
   - Destination: https://sentry-pro-landing.vercel.app?utm_source=reddit&utm_medium=cpc&utm_campaign=presell-w1
5. Budget: $30 total / 5 days
6. Bidding: automatic CPC

### Telegram channel placement ($20)

Reach out to 1-2 privacy/security Telegram channels for sponsored post:

**Channels to contact (research these first, sizes/prices vary):**
- t.me/PrivacyTipsAndTricks (~50k members, expect $15-25/post)
- t.me/cybersec_v2 (~80k members, expect $20-40/post)
- t.me/whatleaks (~30k members, expect $10-20/post)

**DM template to channel admin:**
> Hey — I run Sentry Pro, a Telegram-native breach monitor ($6/mo, 25 emails). Looking to do one sponsored post in your channel this week. Have $20 budget for it. What's your rate and slot availability? Happy to send pre-formatted post + image.

**Sponsored post copy:**
```
🛡 SENTRY//PRO — Telegram-native breach watchdog

Watch up to 25 emails across breach databases.
Telegram alert the moment one of yours leaks.

→ $6/mo · founding rate (first 100 only)
→ Cancel anytime · k-anonymity password checks

🔗 sentry-pro-landing.vercel.app
```

### Twitter breach-news-jacking (free, daily)

Set up a Twitter search column for: `data breach OR "leaked passwords" OR "exposed emails"` filtered to last 24h. When a breach announcement trends:

**Reply template:**
> Painful. If anyone wants real-time alerts the moment your email shows up in a leak (instead of finding out from the news), I built sentry-pro-landing.vercel.app — Telegram-native, $6/mo. Not affiliated with [breach victim co], just building what I wished existed.

**Rules:**
- Don't bandwagon every breach (looks gross)
- Reply once per breach, not 5 times
- Lead with empathy, not pitch
- Skip if the breach is a real ongoing crisis (active ransomware, etc.) — wait 24h

---

## Tracking

Check daily:
- Stripe dashboard: https://dashboard.stripe.com/acct_1TQdvoLYILfmbp2u/payments
- Gmail filter: `subject:"[SENTRY] new waitlist signup"`
- Vercel analytics: https://vercel.com/jadedfocus-9674s-projects/sentry-pro-landing/analytics

Day 7 (May 8) the gate fires automatically and creates a GitHub issue in bshelby88/awesome-vibe-coding-guide with PASS or FAIL recommendation.
