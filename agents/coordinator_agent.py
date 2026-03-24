"""
Agent 7 — Coordinator Agent (The Brain)
Orchestrates all other agents, combines insights, prioritises actions,
and produces a weekly dashboard summary.
"""

import json
from datetime import datetime
from .base_agent import BaseAgent
from .feedback_agent import FeedbackAgent
from .access_agent import AccessAgent
from .communication_agent import CommunicationAgent
from .reactivation_agent import ReactivationAgent
from .digital_presence_agent import DigitalPresenceAgent
from .reputation_agent import ReputationAgent


PRIORITY_MATRIX = {
    "appointment_access": 1,
    "slow_response": 2,
    "outdated_digital": 3,
    "pricing_transparency": 4,
    "communication": 5,
    "other": 6,
}


class CoordinatorAgent(BaseAgent):
    """Runs all agents and synthesises findings into a weekly action dashboard."""

    def __init__(self):
        super().__init__("CoordinatorAgent")

    def _assess_status(self, value: float, thresholds: dict) -> str:
        if value >= thresholds.get("green", 80):
            return "green"
        elif value >= thresholds.get("amber", 60):
            return "amber"
        return "red"

    def run(self) -> dict:
        self.log("=" * 60)
        self.log("SMILE DUBLIN — WEEKLY RETENTION DASHBOARD")
        self.log(f"Generated: {self.timestamp}")
        self.log("=" * 60)

        # Run all agents
        self.log("Running Feedback Intelligence Agent...")
        feedback_result = FeedbackAgent().run()

        self.log("Running Access Optimisation Agent...")
        access_result = AccessAgent().run()

        self.log("Running Communication Agent...")
        comms_result = CommunicationAgent().run()

        self.log("Running Reactivation Agent...")
        reactivation_result = ReactivationAgent().run()

        self.log("Running Digital Presence Agent...")
        digital_result = DigitalPresenceAgent().run()

        self.log("Running Reputation Management Agent...")
        reputation_result = ReputationAgent().run()

        # — Extract key metrics
        top_issue = feedback_result["summary"]["top_issue"]
        top_issue_pct = feedback_result["summary"]["top_issue_percentage"]
        avg_rating = feedback_result["summary"]["average_google_rating"]
        utilisation = access_result["summary"]["utilisation_pct"]
        available_slots = access_result["summary"]["available"]
        messages_queued = comms_result["summary"]["total_messages_queued"]
        inactive_patients = reactivation_result["summary"]["total_inactive"]
        estimated_recovery = reactivation_result["summary"]["estimated_patients_recovered"]
        high_seo_issues = len([s for s in digital_result["seo_issues"] if s["priority"] == "high"])
        unresponded_reviews = reputation_result["summary"]["unresponded_reviews"]
        reviews_needed = reputation_result["summary"]["reviews_needed_to_reach_target"]

        # — Causal chain analysis (key insight)
        causal_chain = {
            "root_cause": "Low appointment availability",
            "effect_1": f"{top_issue_pct}% of negative feedback about '{top_issue.replace('_', ' ')}'",
            "effect_2": "Patients switching to Bright Dental (same-day advantage)",
            "effect_3": f"Google rating at {avg_rating}/5 — below target of 4.6",
            "effect_4": f"{inactive_patients} patients now inactive",
            "compound_effect": "Reduced bookings + declining reputation = revenue loss",
        }

        # — Priority action plan
        priority_actions = [
            {
                "rank": 1,
                "action": "Add same-day appointment slots",
                "agent": "AccessAgent",
                "impact": "High",
                "effort": "Low",
                "timeline": "This week",
                "metric": "Booking rate",
                "detail": f"Contact {min(5, access_result['summary']['available'])} waitlisted patients immediately",
            },
            {
                "rank": 2,
                "action": "Launch reactivation SMS campaign",
                "agent": "ReactivationAgent",
                "impact": "High",
                "effort": "Low",
                "timeline": "This week",
                "metric": "Patients recovered",
                "detail": f"Target {inactive_patients} inactive patients — estimated {estimated_recovery} recovered",
            },
            {
                "rank": 3,
                "action": "Respond to Google reviews + request new reviews",
                "agent": "ReputationAgent",
                "impact": "High",
                "effort": "Low",
                "timeline": "Today",
                "metric": "Google rating",
                "detail": f"Respond to {unresponded_reviews} unresponded reviews. Need {reviews_needed} more 5-star reviews",
            },
            {
                "rank": 4,
                "action": "Fix website booking & mobile experience",
                "agent": "DigitalPresenceAgent",
                "impact": "High",
                "effort": "Medium",
                "timeline": "This week",
                "metric": "Online bookings",
                "detail": f"Fix {high_seo_issues} high-priority SEO issues. Add Calendly booking widget",
            },
            {
                "rank": 5,
                "action": "Send recall reminders to overdue patients",
                "agent": "CommunicationAgent",
                "impact": "Medium",
                "effort": "Low",
                "timeline": "Monday",
                "metric": "Appointment bookings",
                "detail": f"Queue {messages_queued} messages across recall, follow-up & re-engagement",
            },
        ]

        # — KPI dashboard
        kpi_dashboard = {
            "google_rating": {
                "value": avg_rating,
                "target": 4.6,
                "status": self._assess_status(avg_rating, {"green": 4.5, "amber": 4.0}),
                "trend": "↗ Improving" if avg_rating > 4.0 else "↘ Needs work",
            },
            "appointment_utilisation": {
                "value": utilisation,
                "target": 85,
                "status": self._assess_status(utilisation, {"green": 80, "amber": 65}),
                "trend": f"{available_slots} open slots this week",
            },
            "inactive_patients": {
                "value": inactive_patients,
                "target": 0,
                "status": "red" if inactive_patients > 10 else "amber",
                "trend": f"Est. {estimated_recovery} recoverable with campaign",
            },
            "messages_queued": {
                "value": messages_queued,
                "target": 10,
                "status": "green" if messages_queued >= 10 else "amber",
                "trend": "Automation ready",
            },
            "unresponded_reviews": {
                "value": unresponded_reviews,
                "target": 0,
                "status": "red" if unresponded_reviews > 5 else "amber",
                "trend": "Draft responses ready",
            },
        }

        # — Expected impact forecast
        impact_forecast = {
            "week_1_2": {
                "actions": ["Same-day slots opened", "Reactivation SMS sent", "Review responses published"],
                "expected_outcomes": [
                    "+8-12% booking rate",
                    "10-15% reactivation response rate",
                    "Google rating +0.2",
                ],
            },
            "week_3_4": {
                "actions": ["Website booking live", "Blog post published", "Communication automation running"],
                "expected_outcomes": [
                    "Online bookings start", "+5% new patient enquiries", "SEO improvement begins"
                ],
            },
            "month_2": {
                "actions": ["Full system running", "A/B test results in"],
                "expected_outcomes": [
                    "10-20% inactive patients recovered",
                    "Google rating approaching 4.5",
                    "Competing with Bright Dental on access",
                ],
            },
        }

        result = {
            "agent": self.name,
            "generated_at": self.timestamp,
            "weekly_summary": {
                "top_issue": top_issue.replace("_", " ").title(),
                "top_issue_percentage": top_issue_pct,
                "google_rating": avg_rating,
                "inactive_patients": inactive_patients,
                "messages_queued": messages_queued,
                "open_slots": available_slots,
                "unresponded_reviews": unresponded_reviews,
            },
            "causal_chain": causal_chain,
            "kpi_dashboard": kpi_dashboard,
            "priority_actions": priority_actions,
            "impact_forecast": impact_forecast,
            "agent_results": {
                "feedback": feedback_result,
                "access": access_result,
                "communication": comms_result,
                "reactivation": reactivation_result,
                "digital_presence": digital_result,
                "reputation": reputation_result,
            },
        }

        self.save_report("coordinator_weekly_dashboard.json", result)

        # Print summary to console
        self.log("")
        self.log("━━━ WEEKLY SUMMARY ━━━")
        self.log(f"📊 Top Issue:         {top_issue.replace('_', ' ').title()} ({top_issue_pct}%)")
        self.log(f"⭐ Google Rating:     {avg_rating}/5.0 (target: 4.6)")
        self.log(f"📅 Open Slots:        {available_slots} this week")
        self.log(f"💬 Messages Queued:   {messages_queued}")
        self.log(f"👥 Inactive Patients: {inactive_patients}")
        self.log(f"🔔 Unresponded Reviews: {unresponded_reviews}")
        self.log("")
        self.log("━━━ TOP ACTIONS THIS WEEK ━━━")
        for a in priority_actions[:3]:
            self.log(f"#{a['rank']} [{a['impact']} impact] {a['action']}")
        self.log("")
        self.log("Full report saved → reports/coordinator_weekly_dashboard.json")

        return result
