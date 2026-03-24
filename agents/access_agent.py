"""
Agent 2 — Access Optimisation Agent
Analyses appointment calendar, identifies unused slots, cancellations,
and peak times. Creates a smart waitlist and suggests same-day openings.
"""

from collections import Counter, defaultdict
from datetime import datetime, date
from .base_agent import BaseAgent


class AccessAgent(BaseAgent):
    """Identifies appointment friction and optimises slot availability."""

    def __init__(self):
        super().__init__("AccessAgent")

    def run(self) -> dict:
        self.log("Analysing appointment calendar...")

        appointments = self.load_csv("appointments.csv")
        patients = self.load_csv("patients.csv")

        # Build patient index
        patient_index = {p["patient_id"]: p for p in patients}

        # Categorise appointments
        available_slots = []
        confirmed_slots = []
        cancelled_slots = []
        day_counts: Counter = Counter()
        type_counts: Counter = Counter()

        for appt in appointments:
            status = appt.get("status", "").lower()
            appt_date = appt.get("date", "")
            appt_type = appt.get("type", "General Checkup")

            # Try parse date to get day of week
            try:
                d = datetime.strptime(appt_date, "%Y-%m-%d")
                dow = d.strftime("%A")
                day_counts[dow] += 1
            except Exception:
                dow = "Unknown"

            if status == "available":
                available_slots.append(appt)
            elif status == "confirmed":
                confirmed_slots.append(appt)
                type_counts[appt_type] += 1
            elif status == "cancelled":
                cancelled_slots.append(appt)

        # Build smart waitlist from inactive patients
        waitlist = []
        for p in patients:
            pid = p["patient_id"]
            status = p.get("status", "")
            if "inactive" in status:
                last = p.get("last_visit", "")
                nps = int(p.get("nps_score", 5))
                # Score: higher NPS = more likely to re-engage; longer inactive = more urgent
                months_inactive = 6 if "6m" in status else 9 if "9m" in status else 12
                priority = round((10 - months_inactive * 0.3) + nps * 0.5, 1)
                waitlist.append({
                    "patient_id": pid,
                    "name": p["name"],
                    "email": p["email"],
                    "phone": p["phone"],
                    "status": status,
                    "last_visit": last,
                    "nps_score": nps,
                    "priority_score": priority,
                })

        waitlist.sort(key=lambda x: x["priority_score"], reverse=True)

        # Slot utilisation
        total_slots = len(appointments)
        utilisation_pct = round(len(confirmed_slots) / total_slots * 100, 1) if total_slots else 0
        cancellation_rate = round(len(cancelled_slots) / total_slots * 100, 1) if total_slots else 0

        # Find best same-day slots (morning, short duration)
        same_day_candidates = [
            s for s in available_slots
            if int(s.get("duration_mins", 60)) <= 45
        ][:5]

        result = {
            "agent": self.name,
            "generated_at": self.timestamp,
            "summary": {
                "total_slots": total_slots,
                "confirmed": len(confirmed_slots),
                "available": len(available_slots),
                "cancelled": len(cancelled_slots),
                "utilisation_pct": utilisation_pct,
                "cancellation_rate": cancellation_rate,
            },
            "peak_days": day_counts.most_common(3),
            "popular_appointment_types": type_counts.most_common(5),
            "available_slots": [
                {
                    "date": s["date"],
                    "time": s["time"],
                    "duration": s["duration_mins"] + " mins",
                    "type": s["type"],
                }
                for s in available_slots[:10]
            ],
            "same_day_candidates": [
                {
                    "date": s["date"],
                    "time": s["time"],
                    "type": s["type"],
                }
                for s in same_day_candidates
            ],
            "smart_waitlist": waitlist[:10],
            "recommendations": [
                f"Reserve {len(same_day_candidates)} same-day emergency slots per week",
                f"Contact top {min(5, len(waitlist))} waitlist patients for available slots",
                f"Cancellation rate is {cancellation_rate}% — implement 48-hr reminder to reduce no-shows",
                "Block 2 same-day slots each morning for walk-ins / short-notice bookings",
            ],
            "auto_messages": [
                {
                    "to": w["name"],
                    "phone": w["phone"],
                    "message": (
                        f"Hi {w['name'].split()[0]}, Smile Dublin here! "
                        f"We have appointments available this week — "
                        f"would you like to book? Reply YES or call us at 01-XXXXXXX 😊"
                    ),
                }
                for w in waitlist[:3]
            ],
        }

        self.save_report("access_report.json", result)
        self.log(
            f"Found {len(available_slots)} open slots. "
            f"Waitlist has {len(waitlist)} inactive patients. "
            f"Utilisation: {utilisation_pct}%"
        )
        return result
