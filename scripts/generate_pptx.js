/**
 * Smile Dublin — Patient Retention AI System
 * PowerPoint Presentation Generator
 * Uses pptxgenjs to create a polished stakeholder deck.
 */

const PptxGenJS = require("pptxgenjs");
const path = require("path");

const pres = new PptxGenJS();
pres.layout = "LAYOUT_16x9";
pres.author = "Smile Dublin AI System";
pres.title = "Patient Retention AI — Smile Dublin";

// ─── Color Palette (Teal Trust + Dark) ──────────────────────────────────────
const C = {
  dark:     "1a2332",
  teal:     "028090",
  seafoam:  "00A896",
  mint:     "02C39A",
  white:    "FFFFFF",
  offwhite: "F0F4F8",
  muted:    "64748B",
  text:     "1E293B",
  red:      "EF4444",
  amber:    "F59E0B",
  green:    "10B981",
  lightbg:  "F8FAFC",
  border:   "E2E8F0",
};

const makeShadow = () => ({
  type: "outer", blur: 8, offset: 3, angle: 135, color: "000000", opacity: 0.12
});


// ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
// SLIDE 1 — Title Slide
// ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
{
  const s = pres.addSlide();
  s.background = { color: C.dark };

  // Left accent bar
  s.addShape(pres.shapes.RECTANGLE, {
    x: 0, y: 0, w: 0.18, h: 5.625, fill: { color: C.mint },
  });

  // Decorative teal circle (top-right)
  s.addShape(pres.shapes.OVAL, {
    x: 7.8, y: -0.6, w: 2.8, h: 2.8,
    fill: { color: C.teal, transparency: 70 }, line: { type: "none" },
  });
  s.addShape(pres.shapes.OVAL, {
    x: 8.5, y: 2.8, w: 1.8, h: 1.8,
    fill: { color: C.seafoam, transparency: 75 }, line: { type: "none" },
  });

  // Tooth emoji placeholder (circle icon)
  s.addShape(pres.shapes.OVAL, {
    x: 0.55, y: 0.8, w: 0.9, h: 0.9,
    fill: { color: C.mint }, line: { type: "none" },
  });
  s.addText("🦷", { x: 0.55, y: 0.78, w: 0.9, h: 0.9, fontSize: 20, align: "center", valign: "middle" });

  // Title
  s.addText("Patient Retention", {
    x: 0.55, y: 1.95, w: 8.5, h: 0.7, margin: 0,
    fontSize: 40, fontFace: "Segoe UI", bold: true, color: C.white,
  });
  s.addText("AI System", {
    x: 0.55, y: 2.6, w: 8.5, h: 0.7, margin: 0,
    fontSize: 40, fontFace: "Segoe UI", bold: true, color: C.mint,
  });

  // Subtitle
  s.addText("7-Agent Intelligence Platform · Smile Dublin Dental Practice", {
    x: 0.55, y: 3.45, w: 8, h: 0.35, margin: 0,
    fontSize: 14, fontFace: "Segoe UI", color: C.white, italic: false,
    charSpacing: 0.5,
  });

  // Bottom bar
  s.addShape(pres.shapes.RECTANGLE, {
    x: 0, y: 5.1, w: 10, h: 0.525, fill: { color: C.teal },
  });
  s.addText("Competing with Bright Dental · Recovering Google Rating · €0 Budget", {
    x: 0.3, y: 5.12, w: 9.4, h: 0.48, margin: 0,
    fontSize: 12, fontFace: "Segoe UI", color: C.white, align: "center", valign: "middle",
  });
}


// ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
// SLIDE 2 — The Problem
// ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
{
  const s = pres.addSlide();
  s.background = { color: C.offwhite };

  s.addShape(pres.shapes.RECTANGLE, {
    x: 0, y: 0, w: 10, h: 0.9, fill: { color: C.dark },
  });
  s.addText("The Problem", {
    x: 0.5, y: 0, w: 9, h: 0.9, margin: 0,
    fontSize: 28, fontFace: "Segoe UI", bold: true, color: C.white, valign: "middle",
  });

  // 4 problem cards
  const problems = [
    { icon: "📅", title: "Hard to Book", desc: "3–5 week waits for routine appointments. Bright Dental offers same-day.", color: C.red },
    { icon: "🌐", title: "Outdated Website", desc: "No online booking. Website looks dated. Mobile unfriendly.", color: C.amber },
    { icon: "⭐", title: "Declining Rating", desc: "Google rating at 3.1/5. Unresponded reviews damaging trust.", color: C.red },
    { icon: "👥", title: "Patient Churn", desc: "11 inactive patients. Many have switched to competitors.", color: C.amber },
  ];

  problems.forEach((p, i) => {
    const x = 0.35 + (i % 2) * 4.7;
    const y = 1.2 + Math.floor(i / 2) * 2.1;

    s.addShape(pres.shapes.RECTANGLE, {
      x, y, w: 4.3, h: 1.8,
      fill: { color: C.white },
      shadow: makeShadow(),
    });
    s.addShape(pres.shapes.RECTANGLE, {
      x, y, w: 0.07, h: 1.8, fill: { color: p.color },
    });
    s.addText(p.icon, {
      x: x + 0.2, y: y + 0.15, w: 0.6, h: 0.6,
      fontSize: 22, align: "center",
    });
    s.addText(p.title, {
      x: x + 0.9, y: y + 0.15, w: 3.2, h: 0.45, margin: 0,
      fontSize: 15, fontFace: "Segoe UI", bold: true, color: C.text,
    });
    s.addText(p.desc, {
      x: x + 0.9, y: y + 0.6, w: 3.2, h: 1.0, margin: 0,
      fontSize: 12, fontFace: "Segoe UI", color: C.muted,
    });
  });
}


// ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
// SLIDE 3 — The Solution: 7 Agents
// ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
{
  const s = pres.addSlide();
  s.background = { color: C.offwhite };

  s.addShape(pres.shapes.RECTANGLE, {
    x: 0, y: 0, w: 10, h: 0.9, fill: { color: C.teal },
  });
  s.addText("The Solution — 7 Specialised AI Agents", {
    x: 0.5, y: 0, w: 9, h: 0.9, margin: 0,
    fontSize: 24, fontFace: "Segoe UI", bold: true, color: C.white, valign: "middle",
  });

  const agents = [
    { num: "1", name: "Feedback Intelligence", icon: "🔍", desc: "Analyses reviews, SMS & feedback to find top complaint themes" },
    { num: "2", name: "Access Optimisation", icon: "📅", desc: "Identifies open slots, builds smart waitlist, suggests same-day blocks" },
    { num: "3", name: "Patient Communication", icon: "💬", desc: "Sends personalised recall reminders, follow-ups & re-engagement SMS" },
    { num: "4", name: "Reactivation", icon: "🔄", desc: "Win-back campaigns for inactive patients with A/B message testing" },
    { num: "5", name: "Digital Presence", icon: "🌐", desc: "Updates website, generates weekly blog posts, fixes SEO issues" },
    { num: "6", name: "Reputation Management", icon: "⭐", desc: "Requests reviews, drafts responses, flags unhappy patients early" },
    { num: "7", name: "Coordinator (Brain)", icon: "🧠", desc: "Orchestrates all agents, produces weekly priority dashboard" },
  ];

  agents.forEach((a, i) => {
    const col = i % 2 === 0 ? 0 : 1;
    const row = Math.floor(i / 2);
    const x = 0.3 + col * 4.8;
    const y = 1.0 + row * 1.05;

    // Agent 7 (Coordinator) spans full width and gets special treatment
    if (i === 6) {
      s.addShape(pres.shapes.RECTANGLE, {
        x: 0.3, y: 1.0 + 3 * 1.05, w: 9.4, h: 0.85,
        fill: { color: C.dark }, shadow: makeShadow(),
      });
      s.addShape(pres.shapes.OVAL, {
        x: 0.45, y: 1.0 + 3 * 1.05 + 0.12, w: 0.6, h: 0.6,
        fill: { color: C.mint }, line: { type: "none" },
      });
      s.addText(a.num, {
        x: 0.45, y: 1.0 + 3 * 1.05 + 0.1, w: 0.6, h: 0.6, margin: 0,
        fontSize: 12, bold: true, color: C.dark, align: "center", valign: "middle",
      });
      s.addText(`${a.icon}  ${a.name}`, {
        x: 1.2, y: 1.0 + 3 * 1.05 + 0.05, w: 3, h: 0.4, margin: 0,
        fontSize: 13, bold: true, color: C.white, valign: "middle",
      });
      s.addText(a.desc, {
        x: 4.3, y: 1.0 + 3 * 1.05 + 0.05, w: 5.2, h: 0.75, margin: 0,
        fontSize: 11, color: C.mint, valign: "middle",
      });
      return;
    }

    s.addShape(pres.shapes.RECTANGLE, {
      x, y, w: 4.3, h: 0.9,
      fill: { color: C.white }, shadow: makeShadow(),
    });
    s.addShape(pres.shapes.OVAL, {
      x: x + 0.1, y: y + 0.15, w: 0.55, h: 0.55,
      fill: { color: C.teal }, line: { type: "none" },
    });
    s.addText(a.num, {
      x: x + 0.1, y: y + 0.13, w: 0.55, h: 0.55, margin: 0,
      fontSize: 12, bold: true, color: C.white, align: "center", valign: "middle",
    });
    s.addText(`${a.icon} ${a.name}`, {
      x: x + 0.78, y: y + 0.06, w: 3.3, h: 0.38, margin: 0,
      fontSize: 13, fontFace: "Segoe UI", bold: true, color: C.text,
    });
    s.addText(a.desc, {
      x: x + 0.78, y: y + 0.44, w: 3.4, h: 0.42, margin: 0,
      fontSize: 10.5, fontFace: "Segoe UI", color: C.muted,
    });
  });
}


// ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
// SLIDE 4 — Key Findings
// ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
{
  const s = pres.addSlide();
  s.background = { color: C.offwhite };

  s.addShape(pres.shapes.RECTANGLE, {
    x: 0, y: 0, w: 10, h: 0.9, fill: { color: C.dark },
  });
  s.addText("Key Findings — This Week", {
    x: 0.5, y: 0, w: 9, h: 0.9, margin: 0,
    fontSize: 28, fontFace: "Segoe UI", bold: true, color: C.white, valign: "middle",
  });

  // Big stat callouts
  const stats = [
    { value: "33%", label: "of negative feedback\nrelates to appointment\naccess", color: C.red },
    { value: "3.1", label: "current Google rating\n(target: 4.6)\n58 reviews needed", color: C.amber },
    { value: "44%", label: "appointment slot\nutilisation\n(target: 85%)", color: C.amber },
    { value: "11", label: "inactive patients\nready for reactivation\ncampaign", color: C.teal },
  ];

  stats.forEach((st, i) => {
    const x = 0.3 + i * 2.35;
    const y = 1.15;
    s.addShape(pres.shapes.RECTANGLE, {
      x, y, w: 2.15, h: 2.6,
      fill: { color: C.white }, shadow: makeShadow(),
    });
    s.addShape(pres.shapes.RECTANGLE, {
      x, y, w: 2.15, h: 0.06, fill: { color: st.color },
    });
    s.addText(st.value, {
      x: x + 0.1, y: y + 0.2, w: 1.95, h: 1.0, margin: 0,
      fontSize: 52, fontFace: "Segoe UI", bold: true, color: st.color,
      align: "center",
    });
    s.addText(st.label, {
      x: x + 0.1, y: y + 1.25, w: 1.95, h: 1.25, margin: 0,
      fontSize: 11, fontFace: "Segoe UI", color: C.muted, align: "center",
    });
  });

  // Root cause callout
  s.addShape(pres.shapes.RECTANGLE, {
    x: 0.3, y: 3.9, w: 9.4, h: 0.7,
    fill: { color: C.teal },
  });
  s.addText(
    "🔗  Root Cause Chain:  Low availability  →  Negative reviews  →  Patients leave for Bright Dental  →  Rating drops",
    {
      x: 0.5, y: 3.9, w: 9.1, h: 0.7, margin: 0,
      fontSize: 12, fontFace: "Segoe UI", color: C.white, valign: "middle", align: "center",
    }
  );
}


// ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
// SLIDE 5 — Priority Action Plan
// ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
{
  const s = pres.addSlide();
  s.background = { color: C.offwhite };

  s.addShape(pres.shapes.RECTANGLE, {
    x: 0, y: 0, w: 10, h: 0.9, fill: { color: C.seafoam },
  });
  s.addText("Priority Action Plan — This Week", {
    x: 0.5, y: 0, w: 9, h: 0.9, margin: 0,
    fontSize: 26, fontFace: "Segoe UI", bold: true, color: C.white, valign: "middle",
  });

  const actions = [
    { rank: "1", title: "Add same-day appointment slots", detail: "Contact top 5 waitlisted patients immediately · Block 2 AM slots daily", impact: "HIGH", time: "Today", color: C.red },
    { rank: "2", title: "Launch reactivation SMS campaign", detail: "Target 11 inactive patients · A/B test two message variants", impact: "HIGH", time: "Tue", color: C.red },
    { rank: "3", title: "Respond to 10 Google reviews", detail: "Draft responses ready · Request reviews from 6 happy patients (NPS ≥ 7)", impact: "HIGH", time: "Today", color: C.amber },
    { rank: "4", title: "Fix website & add online booking", detail: "Add Calendly widget · Fix 3 high-priority SEO issues · Mobile optimise", impact: "HIGH", time: "This week", color: C.amber },
    { rank: "5", title: "Send 15 recall reminders", detail: "Patients overdue for 6-month check-up · Schedule Monday 9am automation", impact: "MED", time: "Mon", color: C.teal },
  ];

  actions.forEach((a, i) => {
    const y = 1.05 + i * 0.85;
    s.addShape(pres.shapes.RECTANGLE, {
      x: 0.3, y, w: 9.4, h: 0.75,
      fill: { color: C.white }, shadow: makeShadow(),
    });
    s.addShape(pres.shapes.OVAL, {
      x: 0.4, y: y + 0.1, w: 0.55, h: 0.55,
      fill: { color: a.color }, line: { type: "none" },
    });
    s.addText(a.rank, {
      x: 0.4, y: y + 0.08, w: 0.55, h: 0.55, margin: 0,
      fontSize: 14, bold: true, color: C.white, align: "center", valign: "middle",
    });
    s.addText(a.title, {
      x: 1.1, y: y + 0.05, w: 5.8, h: 0.34, margin: 0,
      fontSize: 13, fontFace: "Segoe UI", bold: true, color: C.text,
    });
    s.addText(a.detail, {
      x: 1.1, y: y + 0.38, w: 5.8, h: 0.3, margin: 0,
      fontSize: 10.5, fontFace: "Segoe UI", color: C.muted,
    });
    // Impact badge
    s.addShape(pres.shapes.RECTANGLE, {
      x: 7.1, y: y + 0.15, w: 0.85, h: 0.42,
      fill: { color: a.color === C.red ? "FEE2E2" : a.color === C.amber ? "FEF3C7" : "CCFBF1" },
    });
    s.addText(a.impact, {
      x: 7.1, y: y + 0.15, w: 0.85, h: 0.42, margin: 0,
      fontSize: 10, bold: true,
      color: a.color === C.red ? C.red : a.color === C.amber ? "D97706" : C.teal,
      align: "center", valign: "middle",
    });
    // Time badge
    s.addShape(pres.shapes.RECTANGLE, {
      x: 8.1, y: y + 0.15, w: 1.45, h: 0.42,
      fill: { color: "E0F2FE" },
    });
    s.addText(a.time, {
      x: 8.1, y: y + 0.15, w: 1.45, h: 0.42, margin: 0,
      fontSize: 10, bold: true, color: "0369A1",
      align: "center", valign: "middle",
    });
  });
}


// ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
// SLIDE 6 — Automation Workflow
// ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
{
  const s = pres.addSlide();
  s.background = { color: C.dark };

  s.addText("End-to-End Automation Workflow", {
    x: 0.5, y: 0.3, w: 9, h: 0.65, margin: 0,
    fontSize: 28, fontFace: "Segoe UI", bold: true, color: C.white,
  });
  s.addText("How the 7 agents work together automatically", {
    x: 0.5, y: 0.9, w: 9, h: 0.35, margin: 0,
    fontSize: 13, fontFace: "Segoe UI", color: C.mint, italic: true,
  });

  const steps = [
    { icon: "📝", label: "Patient leaves review", agent: "Trigger" },
    { icon: "🔍", label: "Feedback Agent detects 'appointment issue'", agent: "FeedbackAgent" },
    { icon: "🧠", label: "Coordinator flags as top priority", agent: "Coordinator" },
    { icon: "📅", label: "Access Agent opens same-day slots", agent: "AccessAgent" },
    { icon: "💬", label: "Comm. Agent messages waitlist", agent: "CommAgent" },
    { icon: "⭐", label: "Reputation Agent requests reviews", agent: "ReputationAgent" },
  ];

  steps.forEach((st, i) => {
    const x = 0.4 + i * 1.55;
    const y = 1.5;

    // Box
    s.addShape(pres.shapes.RECTANGLE, {
      x, y, w: 1.4, h: 2.2,
      fill: { color: "FFFFFF", transparency: 90 },
      line: { color: C.seafoam, width: 1 },
    });

    // Icon circle
    s.addShape(pres.shapes.OVAL, {
      x: x + 0.38, y: y + 0.15, w: 0.65, h: 0.65,
      fill: { color: C.teal }, line: { type: "none" },
    });
    s.addText(st.icon, {
      x: x + 0.38, y: y + 0.13, w: 0.65, h: 0.65, margin: 0,
      fontSize: 18, align: "center", valign: "middle",
    });

    s.addText(st.label, {
      x: x + 0.05, y: y + 0.9, w: 1.3, h: 0.9, margin: 0,
      fontSize: 10, fontFace: "Segoe UI", color: C.white, align: "center",
    });
    s.addText(st.agent, {
      x: x + 0.05, y: y + 1.82, w: 1.3, h: 0.3, margin: 0,
      fontSize: 9, fontFace: "Segoe UI", color: C.mint,
      align: "center", italic: true,
    });

    // Arrow between steps
    if (i < steps.length - 1) {
      s.addShape(pres.shapes.RECTANGLE, {
        x: x + 1.42, y: y + 0.55, w: 0.12, h: 0.04,
        fill: { color: C.seafoam },
      });
      s.addText("→", {
        x: x + 1.38, y: y + 0.42, w: 0.2, h: 0.3, margin: 0,
        fontSize: 14, color: C.mint, align: "center",
      });
    }
  });

  // Tool stack at bottom
  s.addShape(pres.shapes.RECTANGLE, {
    x: 0.4, y: 4.0, w: 9.2, h: 0.55,
    fill: { color: C.teal, transparency: 30 },
  });
  s.addText("Tech Stack (€0):  Python  ·  Google Sheets  ·  Twilio SMS  ·  Calendly  ·  Zapier/Make  ·  OpenAI / Ollama", {
    x: 0.5, y: 4.0, w: 9.1, h: 0.55, margin: 0,
    fontSize: 11, fontFace: "Segoe UI", color: C.white, align: "center", valign: "middle",
  });
}


// ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
// SLIDE 7 — Expected Impact
// ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
{
  const s = pres.addSlide();
  s.background = { color: C.offwhite };

  s.addShape(pres.shapes.RECTANGLE, {
    x: 0, y: 0, w: 10, h: 0.9, fill: { color: C.mint },
  });
  s.addText("Expected Impact — 8 Week Outlook", {
    x: 0.5, y: 0, w: 9, h: 0.9, margin: 0,
    fontSize: 26, fontFace: "Segoe UI", bold: true, color: C.white, valign: "middle",
  });

  // Three timeline columns
  const phases = [
    {
      phase: "Weeks 1–2",
      subtitle: "Immediate wins",
      color: C.teal,
      bullets: ["+8–12% booking rate", "10–15% reactivation response", "Google rating +0.2", "10 reviews responded to"],
    },
    {
      phase: "Weeks 3–4",
      subtitle: "Systems online",
      color: C.seafoam,
      bullets: ["Online booking (Calendly) live", "+5% new patient enquiries", "SEO improvements indexed", "First blog post driving traffic"],
    },
    {
      phase: "Month 2",
      subtitle: "Full impact",
      color: C.mint,
      bullets: ["10–20% inactive patients back", "Google rating → 4.5+", "Competing with Bright Dental", "A/B test winner identified"],
    },
  ];

  phases.forEach((ph, i) => {
    const x = 0.4 + i * 3.1;
    s.addShape(pres.shapes.RECTANGLE, {
      x, y: 1.05, w: 2.9, h: 4.0,
      fill: { color: C.white }, shadow: makeShadow(),
    });
    s.addShape(pres.shapes.RECTANGLE, {
      x, y: 1.05, w: 2.9, h: 0.55, fill: { color: ph.color },
    });
    s.addText(ph.phase, {
      x: x + 0.1, y: 1.07, w: 2.7, h: 0.32, margin: 0,
      fontSize: 14, fontFace: "Segoe UI", bold: true, color: C.white,
    });
    s.addText(ph.subtitle, {
      x: x + 0.1, y: 1.38, w: 2.7, h: 0.22, margin: 0,
      fontSize: 10, fontFace: "Segoe UI", color: C.white, italic: true,
    });

    ph.bullets.forEach((b, j) => {
      s.addShape(pres.shapes.OVAL, {
        x: x + 0.18, y: 1.78 + j * 0.75, w: 0.15, h: 0.15,
        fill: { color: ph.color }, line: { type: "none" },
      });
      s.addText(b, {
        x: x + 0.42, y: 1.72 + j * 0.75, w: 2.35, h: 0.35, margin: 0,
        fontSize: 11.5, fontFace: "Segoe UI", color: C.text,
      });
    });
  });
}


// ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
// SLIDE 8 — Closing / Call to Action
// ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
{
  const s = pres.addSlide();
  s.background = { color: C.dark };

  // Decorative shapes
  s.addShape(pres.shapes.OVAL, {
    x: -0.5, y: 3.5, w: 3.5, h: 3.5,
    fill: { color: C.teal, transparency: 75 }, line: { type: "none" },
  });
  s.addShape(pres.shapes.OVAL, {
    x: 8.2, y: -0.8, w: 2.5, h: 2.5,
    fill: { color: C.mint, transparency: 80 }, line: { type: "none" },
  });

  s.addText("Start Winning Back Patients", {
    x: 0.5, y: 0.7, w: 9, h: 0.8, margin: 0,
    fontSize: 38, fontFace: "Segoe UI", bold: true, color: C.white, align: "center",
  });
  s.addText("Today.", {
    x: 0.5, y: 1.45, w: 9, h: 0.7, margin: 0,
    fontSize: 38, fontFace: "Segoe UI", bold: true, color: C.mint, align: "center",
  });

  s.addText(
    "The system is built. The data is loaded. 15 messages are queued. 13 appointment slots are open.\n" +
    "All that's needed is to run it.",
    {
      x: 1.5, y: 2.3, w: 7, h: 0.9, margin: 0,
      fontSize: 14, fontFace: "Segoe UI", color: C.white, align: "center",
    }
  );

  // CTA buttons
  const ctas = [
    { text: "Run: python main.py", bg: C.teal },
    { text: "Open: dashboard/index.html", bg: C.seafoam },
    { text: "Deploy on schedule", bg: "1a5276" },
  ];
  ctas.forEach((cta, i) => {
    s.addShape(pres.shapes.RECTANGLE, {
      x: 0.9 + i * 2.9, y: 3.5, w: 2.5, h: 0.7,
      fill: { color: cta.bg },
    });
    s.addText(cta.text, {
      x: 0.9 + i * 2.9, y: 3.5, w: 2.5, h: 0.7, margin: 0,
      fontSize: 11, fontFace: "Consolas", bold: true, color: C.white,
      align: "center", valign: "middle",
    });
  });

  s.addText("Built with AI · €0 Budget · Smile Dublin Dental Practice · 2026", {
    x: 0.5, y: 4.9, w: 9, h: 0.4, margin: 0,
    fontSize: 11, fontFace: "Segoe UI", color: C.muted, align: "center",
  });
}


// ─── Write file ──────────────────────────────────────────────────────────────
const outPath = path.join(__dirname, "../Smile_Dublin_Retention_AI.pptx");
pres.writeFile({ fileName: outPath })
  .then(() => console.log("✅  Presentation saved → " + outPath))
  .catch(err => { console.error("Error:", err); process.exit(1); });
