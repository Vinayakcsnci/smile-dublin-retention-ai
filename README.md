# 🦷 Smile Dublin — Patient Retention AI System

A multi-agent AI system to reduce patient churn, improve appointment access, and recover Google ratings — all for €0 using free tools.

## 🤖 The 7 Agents

| Agent | Purpose | Output |
|-------|---------|--------|
| **Feedback Intelligence** | Analyses reviews, SMS, email feedback | Top complaint themes + sentiment |
| **Access Optimisation** | Finds open slots, builds smart waitlist | Same-day slot recommendations |
| **Patient Communication** | Personalised recall, follow-up, re-engagement | Queued SMS campaigns |
| **Reactivation** | Wins back inactive patients via A/B campaigns | Segmented win-back messages |
| **Digital Presence** | Updates website, generates blog posts, fixes SEO | Content + SEO action list |
| **Reputation Management** | Review requests, responses, internal alerts | Draft review responses |
| **Coordinator (Brain)** | Orchestrates all agents, weekly dashboard | Prioritised action plan |

## 🚀 Quick Start

```bash
# Clone the repo
git clone https://github.com/YOUR_USERNAME/smile-dublin-retention-ai.git
cd smile-dublin-retention-ai

# No dependencies needed for basic usage (uses Python stdlib only)
# Run the full system
python main.py

# Run a single agent
python main.py --agent feedback
python main.py --agent access
python main.py --agent reputation

# See all options
python main.py --list
```

## 📁 Project Structure

```
smile-dublin-retention-ai/
├── agents/
│   ├── base_agent.py             # Shared utilities
│   ├── feedback_agent.py         # Agent 1: Feedback Intelligence
│   ├── access_agent.py           # Agent 2: Access Optimisation
│   ├── communication_agent.py    # Agent 3: Patient Communication
│   ├── reactivation_agent.py     # Agent 4: Reactivation
│   ├── digital_presence_agent.py # Agent 5: Digital Presence
│   ├── reputation_agent.py       # Agent 6: Reputation Management
│   └── coordinator_agent.py      # Agent 7: Coordinator (Brain)
├── data/
│   ├── patients.csv              # Patient database
│   ├── reviews.csv               # Google reviews
│   ├── appointments.csv          # Appointment calendar
│   └── feedback.csv              # SMS/email/staff feedback
├── dashboard/
│   └── index.html                # Interactive weekly dashboard
├── reports/                      # Auto-generated JSON reports
├── config.py                     # Configuration & API keys
├── main.py                       # Entry point
└── requirements.txt
```

## 📊 Reports Generated

After running, check the `reports/` folder:

- `feedback_report.json` — Top complaint themes
- `access_report.json` — Slot availability + waitlist
- `communication_report.json` — Queued messages
- `reactivation_report.json` — Win-back campaigns
- `digital_presence_report.json` — SEO + content plan
- `reputation_report.json` — Review strategy
- `coordinator_weekly_dashboard.json` — Full weekly summary

## 🛠 Tech Stack (€0 Budget)

| Tool | Purpose | Cost |
|------|---------|------|
| Python 3.x | Agent logic | Free |
| Google Sheets | Patient database | Free |
| Calendly | Online booking | Free tier |
| Twilio | SMS messaging | ~€0.05/SMS |
| SendGrid | Email | Free tier (100/day) |
| Zapier / Make | Automation | Free tier |
| OpenAI / Ollama | Enhanced LLM analysis | Free tier / Local |

## 🔧 Configuration

Edit `config.py` to add:
- Practice details (name, phone, website)
- Twilio credentials (SMS)
- SendGrid credentials (email)
- Booking system URL (Calendly)
- LLM API key (optional)

## 📈 Expected Impact

- 10–20% of inactive patients recovered
- Google rating: 4.2 → 4.6+ within 4–8 weeks
- Reduced appointment wait times
- Compete with Bright Dental on same-day access
- Automated patient communication (no extra staff)

## 🔄 Automation Workflow

```
Patient leaves review
        ↓
Feedback Agent detects "appointment issue"
        ↓
Coordinator flags as top priority
        ↓
Access Agent opens same-day slots
        ↓
Communication Agent messages waitlist
        ↓
Reputation Agent asks happy patients for reviews
```

---

Built for Smile Dublin | Powered by AI | €0 budget
