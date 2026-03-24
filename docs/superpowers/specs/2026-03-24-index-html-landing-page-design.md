# Design Spec: Smile Dublin Landing Page (index.html)
Date: 2026-03-24

## Overview
A single self-contained `index.html` at the repo root. A public-facing portfolio/demo landing page that showcases the Smile Dublin Patient Retention AI System to any audience (clients, investors, general public). No build tools, no frameworks — just HTML, CSS, and vanilla JS with CDN dependencies.

## Audience
General public / portfolio demo — needs to look polished and tell the full story without requiring any technical knowledge.

## Architecture
- **Single file:** `index.html` at repo root
- **Dependencies (CDN only):**
  - Chart.js 4.4.1 — for dashboard charts
  - Google Fonts (Inter) — typography
- **No frameworks, no build step**
- **Scroll animations:** IntersectionObserver API (vanilla JS)

## Head / Meta Tags
```html
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Smile Dublin — AI Patient Retention System</title>
<meta name="description" content="A 7-agent AI system that reduces patient churn, improves appointment access, and recovers Google ratings for Smile Dublin dental practice.">
<meta property="og:title" content="Smile Dublin — AI Patient Retention System">
<meta property="og:description" content="See how 7 AI agents recover lost patients, fix appointment friction, and push Google rating from 3.1 to 4.6+.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://vinayakcsnci.github.io/smile-dublin-retention-ai/">
<meta name="twitter:card" content="summary_large_image">
```

## Page Sections (top to bottom)

### 1. Nav (sticky)
- Logo: 🦷 + "Smile Dublin AI"
- Right: "View on GitHub" button linking to `https://github.com/Vinayakcsnci/smile-dublin-retention-ai`
- ARIA: `<nav aria-label="Main navigation">`

### 2. Hero (full viewport, dark navy gradient)
- Headline: "AI-Powered Patient Retention for Smile Dublin"
- Subheadline: "Losing patients to Bright Dental? A 3.1 Google rating? 7 AI agents fix all of it — for €0."
- 3 animated stat counters (count up from 0 on page load, 1.5s duration, ease-out):
  - `3.1` — Current Google Rating
  - `11` — Inactive Patients
  - `7` — AI Agents Running
- CTA button: "See the Dashboard ↓" (smooth-scrolls to #dashboard)

### 3. The Problem (3 cards, fade-in on scroll)
- Card 1: ⭐ Google Rating 3.1 / 5 — "Patients check reviews before booking. 3.1 sends them elsewhere."
- Card 2: 👥 11 Inactive Patients — "Silent churn. Each lost patient = €500–2000/year in lost revenue."
- Card 3: 📅 Appointment Friction — "Bright Dental offers same-day. Smile Dublin can't compete — yet."

### 4. How It Works — 6-Step Workflow
A numbered horizontal flow (wraps to vertical on mobile):
1. Patient leaves a negative review
2. Feedback Agent detects "appointment issue"
3. Coordinator flags as top priority
4. Access Agent opens same-day slots
5. Communication Agent messages the waitlist
6. Reputation Agent asks happy patients for reviews

### 5. The Solution — 7 Agent Cards (fade-in on scroll)
- Responsive grid: 3 cols (desktop) → 2 cols (tablet) → 1 col (mobile)
- Each card: emoji icon, agent name, one-sentence description, teal accent border on hover
- No additional Chart.js canvases in this section (to avoid ID collision with dashboard section)
- Agents:
  | Emoji | Name | Description |
  |-------|------|-------------|
  | 🔍 | Feedback Intelligence | Analyses reviews and SMS to find why patients leave |
  | 📅 | Access Optimisation | Identifies open slots and builds a smart waitlist |
  | 💬 | Patient Communication | Sends personalised recall, follow-up, and re-engagement SMS |
  | 🔄 | Reactivation | Runs A/B campaigns to win back inactive patients |
  | 🌐 | Digital Presence | Updates website, fixes SEO, generates blog content |
  | ⭐ | Reputation Management | Requests reviews, drafts responses, protects rating |
  | 🧠 | Coordinator (Brain) | Orchestrates all agents and produces the weekly dashboard |

### 6. Live Dashboard (inline, id="dashboard")
- Section title: "Live Intelligence Dashboard — Week of 24 March 2026"
- The body markup, CSS, and scripts from `dashboard/index.html` are **manually extracted and placed directly in `index.html` at authoring time** (not fetched at runtime via JS).
- The dashboard's own `<header>` and `<footer>` elements are stripped before inlining to avoid visual duplication with the landing page nav/footer.
- The dashboard's `font-family` rule is updated from `'Segoe UI', system-ui` to `'Inter', system-ui` for visual consistency.
- Canvas IDs (`themeChart`, `sentimentChart`, `apptChart`) are unique within the file — no duplicate IDs introduced elsewhere.

### 7. Impact Timeline (3 cards)
- Section title: "Expected Impact"
- Cards: Week 1–2, Week 3–4, Month 2
- Coloured top borders: `#028090`, `#00A896`, `#02C39A`
- Bullet list per phase (from existing dashboard content)

### 8. Footer
- Tech stack badges: Python · Chart.js · Twilio · Calendly · SendGrid
- GitHub link: `https://github.com/Vinayakcsnci/smile-dublin-retention-ai`
- Tagline: "Built for Smile Dublin · Powered by 7 AI Agents · €0 budget"

## Visual Design
- **Colour palette:** `#028090` (teal), `#00A896` (seafoam), `#02C39A` (mint), `#1a2332` (dark navy), `#f0f4f8` (light bg), white cards
- **Typography:** Inter (Google Fonts) throughout, including inlined dashboard content. Hero headline: `clamp(36px, 6vw, 72px)`.
- **Cards:** white bg, `border-radius: 14px`, subtle `box-shadow`, `1px solid #e2e8f0` border
- **Scroll animations:** `.fade-in` class, IntersectionObserver fires once per element, transition: `opacity 0s→1, translateY 24px→0, 0.5s ease`
- **Responsive:** CSS Grid with `auto-fit`, collapses cleanly on mobile

## Accessibility
- `<html lang="en">`
- `<nav aria-label="Main navigation">`
- Buttons have visible focus rings
- All emoji in agent cards wrapped in `aria-hidden="true"` with adjacent text label

## Deployment
- GitHub Pages project site from `main` branch, root `/`
- Canonical URL: `https://vinayakcsnci.github.io/smile-dublin-retention-ai/`
- Note: this is a project site (not user site), so the URL has a `/smile-dublin-retention-ai/` path prefix — all asset paths in `index.html` are relative, which works correctly
- No `_config.yml`, `404.html`, or Jekyll configuration needed
- GitHub Pages must be enabled in repo Settings → Pages → Source: Deploy from branch `main`, folder `/root`

## Success Criteria
- Looks like a real product/SaaS landing page
- Tells the full story: problem → how it works → agents → dashboard → impact
- All 3 charts render correctly
- Stat counters animate on load
- Mobile responsive
- Single file, no build step
- Deploys and loads correctly at GitHub Pages URL
