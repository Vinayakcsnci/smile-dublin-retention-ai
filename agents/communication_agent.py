"""
Agent 3 — Patient Communication Agent
Improves engagement via personalised SMS and email messages.
Sends recall reminders, post-visit follow-ups, and re-engagement messages.
"""

from datetime import datetime, timedelta
from .base_agent import BaseAgent


def months_since(date_str: str) -> float:
    try:
        last = datetime.strptime(date_str, "%Y-%m-%d")
        delta = datetime.now() - last
        return round(delta.days / 30.4, 1)
    except Exception:
        return 0.0


RECALL_INTERVAL_MONTHS = 6  # Standard dental recall period


class CommunicationAgent(BaseAgent):
    """Generates personalised communication campaigns for patient engagement."""

    def __init__(self):
        super().__init__("CommunicationAgent")

    def _build_recall_message(self, patient: dict, months: float) -> dict:
        first_name = patient["name"].split()[0]
        treatment = patient.get("treatment_type", "check-up")
        return {
            "type": "recall_reminder",
            "patient_id": patient["patient_id"],
            "name": patient["name"],
            "channel": "SMS",
            "to": patient["phone"],
            "subject": "Time for your dental check-up!",
            "message": (
                f"Hi {first_name}, it's been {months:.0f} months since your last "
                f"visit to Smile Dublin! Time for your {treatment} — "
                f"book online: smiledublin.ie/book or call 01-XXXXXXX 🦷"
            ),
            "priority": "high" if months > 12 else "medium",
        }

    def _build_followup_message(self, patient: dict) -> dict:
        first_name = patient["name"].split()[0]
        return {
            "type": "post_visit_followup",
            "patient_id": patient["patient_id"],
            "name": patient["name"],
            "channel": "SMS",
            "to": patient["phone"],
            "subject": "How was your visit?",
            "message": (
                f"Hi {first_name}, thanks for visiting Smile Dublin today! "
                f"We hope everything went well 😊 If you have any questions "
                f"or concerns, just reply to this message. "
                f"See you at your next appointment!"
            ),
            "priority": "low",
        }

    def _build_reengagement_message(self, patient: dict, months: float) -> dict:
        first_name = patient["name"].split()[0]
        return {
            "type": "re_engagement",
            "patient_id": patient["patient_id"],
            "name": patient["name"],
            "channel": "SMS",
            "to": patient["phone"],
            "subject": "We miss you at Smile Dublin!",
            "message": (
                f"Hi {first_name}, we haven't seen you in a while and just "
                f"wanted to check in 👋 We've added new same-day appointments "
                f"and improved our booking system. "
                f"We'd love to see you again — book at smiledublin.ie/book"
            ),
            "priority": "high",
        }

    def run(self) -> dict:
        self.log("Generating personalised communication campaigns...")

        patients = self.load_csv("patients.csv")
        appointments = self.load_csv("appointments.csv")

        # Build set of patients with upcoming confirmed appointments
        confirmed_today = {
            a["patient_id"]
            for a in appointments
            if a.get("status") == "confirmed"
            and a.get("date") == datetime.now().strftime("%Y-%m-%d")
        }

        recall_messages = []
        followup_messages = []
        reengagement_messages = []

        for p in patients:
            pid = p["patient_id"]
            last_visit = p.get("last_visit", "")
            status = p.get("status", "active")

            if not last_visit:
                continue

            months = months_since(last_visit)

            # Post-visit follow-up (if had appointment today)
            if pid in confirmed_today:
                followup_messages.append(self._build_followup_message(p))

            # Recall reminder (due for check-up)
            elif "active" in status and months >= RECALL_INTERVAL_MONTHS:
                recall_messages.append(self._build_recall_message(p, months))

            # Re-engagement (inactive patients)
            elif "inactive" in status:
                reengagement_messages.append(
                    self._build_reengagement_message(p, months)
                )

        # Sort by priority
        def priority_order(m):
            return {"high": 0, "medium": 1, "low": 2}.get(m["priority"], 3)

        recall_messages.sort(key=priority_order)
        reengagement_messages.sort(key=priority_order)

        all_messages = recall_messages + followup_messages + reengagement_messages

        result = {
            "agent": self.name,
            "generated_at": self.timestamp,
            "summary": {
                "recall_reminders": len(recall_messages),
                "post_visit_followups": len(followup_messages),
                "reengagement_messages": len(reengagement_messages),
                "total_messages_queued": len(all_messages),
            },
            "campaigns": {
                "recall_reminders": recall_messages[:5],
                "post_visit_followups": followup_messages[:5],
                "reengagement": reengagement_messages[:5],
            },
            "insights": [
                f"{len(recall_messages)} patients are overdue for a recall check-up",
                f"{len(reengagement_messages)} inactive patients targeted for re-engagement",
                f"{len(followup_messages)} post-visit follow-ups ready to send today",
            ],
            "recommended_schedule": {
                "recall_reminders": "Send every Monday 9am",
                "post_visit_followups": "Send same evening as appointment",
                "reengagement": "Send first Tuesday of each month",
            },
        }

        self.save_report("communication_report.json", result)
        self.log(
            f"Queued {len(all_messages)} messages: "
            f"{len(recall_messages)} recalls, "
            f"{len(reengagement_messages)} re-engagements, "
            f"{len(followup_messages)} follow-ups"
        )
        return result
