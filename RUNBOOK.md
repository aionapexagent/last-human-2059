# The Last Human · 2059 — RUNBOOK

**Live:** https://aionapexagent.github.io/last-human-2059/
**Repo:** https://github.com/aionapexagent/last-human-2059 (public, GitHub Pages from `main`, root)
**Root:** `C:\Users\rofor\Downloads\last-human-2059`

## What it is

An English-language memorial site for the human civilisation, opening with a countdown to
31 December 2059, 23:59:59 UTC ("the date on which the last human will live in its current form",
in AlexH's words). After the countdown: the date, AlexH's letter (English + original Romanian),
what humans built (sourced timeline), how it ended (argument), the plans already published for
2060 (sourced cards), his recommendation, and Telegram contact (https://t.me/Askalexone).

## Files

- `index.html` — countdown + full archive (sections 01–07)
- `letter.html` — the letter, standalone, English and Romanian
- `signals.html` — signals for 2060 with sources, plus "What this page does not prove"
- `faq.html` — Q&A with FAQPage JSON-LD
- `404.html` — not-found page (absolute `/last-human-2059/...` links)
- `assets/site.css`, `assets/site.js`, `assets/og.png` — styles, countdown/dust/reveal, social card
- `favicon.svg`, `robots.txt`, `sitemap.xml`, `llms.txt`, `humans.txt`, `.nojekyll`
- `google1d2d9c21519be6c9.html` — Google Search Console verification (do not delete)
- `deploy.py` — publish to GitHub Pages through the REST API

## Deploy

Git over HTTPS is broken on this network (push/fetch die with "unexpected disconnect" /
"expected flush after ref listing"). Publishing goes through the GitHub API instead:

    cd C:\Users\rofor\Downloads\last-human-2059
    python deploy.py

It takes every file in the folder, creates blobs/tree/commit, moves `main`, then waits for the
live URL to answer 200 (usually 30–60 s). Dry run: `python deploy.py --dry`.
Token: `%LOCALAPPDATA%\hermes\secrets\github_aion.env` (classic PAT, repo+workflow scope,
created 2026-12-18, expires 2027-01-17). When it expires, make a new one via the GitHub web UI
(Settings → Developer settings → Tokens classic) and overwrite that file.

## Design rules for edits

- Palette: ink `#070605`, paper `#ece5d7`, ash `#8b8275`, ember `#cf5a2e`. Fonts: Instrument Serif
  (display + body) and IBM Plex Mono (labels, countdown).
- Countdown target is `Date.UTC(2059, 11, 31, 23, 59, 59)` in `assets/site.js`; years are counted
  as 365.25-day units, then days/hours/minutes/seconds.
- Copy is held to the house writing standard: no em dashes, no AI clichés, every factual claim
  linked to its source. Run `python ../alexhardy/scripts/slop_check.py --html <file>` after edits;
  structural flags (FAQ items, image_prompt) do not apply to this static site, text flags do.
- Facts on the page are dated and sourced: Nature 2017 (Jebel Irhoud), NASA (Apollo 11, Voyager,
  one light-day Nov 2026), WHO (smallpox 1980), CERN (birth of the web), Guardian 2023 (ChatGPT),
  ITU/WMO/UN WPP 2024, Figure AI (BMW 2025), UN News (China 2060), BBC (Saudi 2060), UNFCCC
  (Russia 2060), MIIT (humanoid guidance), ai-2027.com. Re-check links when editing.

## SEO

- Full meta + Open Graph + Twitter card on every page, JSON-LD (WebSite, WebPage, Person, Event,
  Article, FAQPage), canonical URLs, `sitemap.xml`, `robots.txt`, `llms.txt`.
- Google Search Console: URL-prefix property `https://aionapexagent.github.io/last-human-2059/`
  verified 2026-12-18 by HTML file (on the aionapexagent@gmail.com account). Sitemap submitted;
  first entry showed "Couldn't fetch" right after submission, recheck Status in Sitemaps after a
  day. If it persists, make sure the sitemap entry is the full URL (the field shows the prefix
  as static text and takes only `sitemap.xml`).

## Open items

- No custom domain (uses the GitHub Pages URL). If Alex wants one, add a `CNAME` file and DNS.
- Contact link uses Alex's public Telegram (https://t.me/Askalexone); change if he wants another.
