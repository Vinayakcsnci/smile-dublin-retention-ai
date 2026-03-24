"""
Agent 4 — Reactivation Agent
Wins back lost patients via targeted campaigns.
Segments inactive patients (6–12m / 12m+) and A/B tests messages.
"""

import random
from datetime import datetime
from .base_agent import BaseAgent


def months_since(date_str: str) -> float:
    try:
        last = datetime.strptime(date_str, "%Y-%m-%d")
        delta = datetime.now() - last
        return round(delta.days / 30.4, 1)
    except Exception:
        return 0.0


# A/B message variants
MESSAGE_VARIANTS = {
    "6_to_12_months": {
        "variant_a": (
            "Hi {name}, it's been a while since we've seen you at Smile Dublin! "
            "We've got new same-day appointments available this week. "
            "Book in 60 seconds at smiledublin.ie/book 🦷"
        ),
        "variant_b": (
            "Hi {name}, your smile matters to us! 😊 "
            "Smile Dublin has improved our booking system — "
            "appointments now available within 48 hours. "
            "Reply YES to get a call back."
        ),
    },
    "12_plus_months": {
        "variant_a": (
            "Hi {name}, we miss you at Smile Dublin! "
            "It's been over a year — a lot has changed here. "
            "New extended hours, easier booking, and same-day slots. "
            "We'd love to welcome you back: smiledublin.ie/book"
        ),
        "variant_b": (
            "Hi {name}, friendly reminder from Smile Dublin 💙 "
            "Your dental health is important! "
            "We're offering a complimentary check-up consultation for returning patients. "
            "Call 01-XXXXXXX or book online."
        ),
    },
}


class ReactivationAgent(BaseAgent):
    """Segments inactive patients and generates targeted win-back campaigns."""

    def __init__(self):
        super().__init__("ReactivationAgent")
        random.seed(42)  # reproducible A/B split

    def run(self) -> dict:
        self.log("Segmenting inactive patients for reactivation...")

        patients = self.load_csv("patients.csv")

        segment_6_12 = []
        segment_12_plus = []

        for p in patients:
            status = p.get("status", "")
            if "inactive" not in status:
                continue

            last_visit = p.get("last_visit", "")
            months = months_since(last_visit)
            name = p["name"].split()[0]

            entry = {
                "patient_id": p["patient_id"],
                "name": p["name"],
                "email": p["email"],
                "phone": p["phone"],
                "last_visit": last_visit,
                "months_inactive": months,
                "nps_score": int(p.get("nps_score", 5)),
                "treatment_type": p.get("treatment_type", ""),
            }

            if 6 <= months < 12:
                variant = "variant_a" if random.random() < 0.5 else "variant_b"
                entry["ab_variant"] = variant
                entry["message"] = MESSAGE_VARIANTS["6_to_12_months"][variant].format(name=name)
                segment_6_12.append(entry)
            elif months >= 12:
                variant = "variant_a" if random.random() < 0.5 else "variant_b"
                entry["ab_variant"] = variant
                entry["message"] = MESSAGE_VARIANTS["12_plus_months"][variant].format(name=name)
                segment_12_plus.append(entry)

        # Sort by NPS (higher score = more likely to return)
        segment_6_12.sort(key=lambda x: x["nps_score"], reverse=True)
        segment_12_plus.sort(key=lambda x: x["nps_score"], reverse=True)

        # AB split stats
        ab_6_12 = {"variant_a": 0, "variant_b": 0}
        ab_12plus = {"variant_a": 0, "variant_b": 0}
        for p in segment_6_12:
            ab_6_12[p["ab_variant"]] += 1
        for p in segment_12_plus:
            ab_12plus[p["ab_variant"]] += 1

        result = {
            "agent": self.name,
            "generated_at": self.timestamp,
            "summary": {
                "total_inactive": len(segment_6_12) + len(segment_12_plus),
                "segment_6_to_12_months": len(segment_6_12),
                "segment_12_plus_months": len(segment_12_plus),
                "expected_reactivation_rate": "10-15%",
                "estimated_patients_recovered": round(
                    (len(segment_6_12) + len(segment_12_plus)) * 0.12
                ),
            },
            "segments": {
                "6_to_12_months": {
                    "patients": segment_6_12,
                    "ab_split": ab_6_12,
                    "strategy": "Highlight improved booking + same-day slots",
                    "channel": "SMS primary, Email secondary",
                    "send_schedule": "Tuesday 10am",
                },
                "12_plus_months": {
                    "patients": segment_12_plus,
                    "ab_split": ab_12plus,
                    "strategy": "Re-introduce practice with offer/hook",
                    "channel": "SMS + Email",
                    "send_schedule": "Wednesday 11am",
                },
            },
            "ab_test_plan": {
                "metric": "Booking conversion rate",
                "duration": "4 weeks",
                "success_threshold": "Variant with >2% higher conversion wins",
                "notes": "Track using unique booking link per variant",
            },
            "insights": [
                f"{len(segment_6_12)} patients inactive 6-12 months — highest chance of recovery",
                f"{len(segment_12_plus)} patients inactive 12+ months — need stronger hook",
                "Patients with NPS ≥ 7 are priority — already have goodwill",
            ],
        }

        self.save_report("reactivation_report.json", result)
        self.log(
            f"Segments → 6-12m: {len(segment_6_12)}, 12m+: {len(segment_12_plus)}. "
            f"Estimated recovery: {result['summary']['estimated_patients_recovered']} patients"
        )
        return result
