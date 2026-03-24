"""
Agent 6 — Reputation Management Agent
Recovers and improves Google rating.
Sends review requests after positive visits, flags unhappy patients internally,
and drafts responses to existing reviews.
"""

from datetime import datetime
from .base_agent import BaseAgent


REVIEW_REQUEST_TEMPLATE = (
    "Hi {name}, thanks for visiting Smile Dublin today! 😊 "
    "We'd love to hear your feedback — could you spare 30 seconds to leave us a Google review? "
    "It really helps us improve and helps others find us. "
    "👉 {review_link} Thank you!"
)

REVIEW_RESPONSE_TEMPLATES = {
    "positive": (
        "Thank you so much, {reviewer}! We're delighted to hear you had a great experience. "
        "Our team works hard to make every visit as comfortable as possible. "
        "We look forward to seeing you again! 😊 — The Smile Dublin Team"
    ),
    "neutral": (
        "Thanks for your feedback, {reviewer}. We're glad the treatment went well and we take your comments "
        "on board. We're always working to improve — please don't hesitate to reach out directly "
        "at hello@smiledublin.ie if we can do anything better. — The Smile Dublin Team"
    ),
    "negative": (
        "We're really sorry to hear about your experience, {reviewer}. "
        "This is not the standard we hold ourselves to and we'd genuinely like the opportunity "
        "to make it right. Please contact us directly at hello@smiledublin.ie or call 01-XXXXXXX "
        "so we can discuss this personally. Thank you for letting us know. — The Smile Dublin Team"
    ),
}

GOOGLE_REVIEW_LINK = "https://g.page/smiledublin/review"


def parse_rating(rating_str: str) -> float:
    try:
        return float(rating_str)
    except Exception:
        return 3.0


class ReputationAgent(BaseAgent):
    """Manages reviews: requests, responses, and internal alerts."""

    def __init__(self):
        super().__init__("ReputationAgent")

    def _draft_response(self, review: dict) -> dict:
        sentiment = review.get("sentiment", "neutral")
        reviewer = f"{'Patient ' + review['patient_id']}"
        return {
            "review_id": review["review_id"],
            "rating": review["rating"],
            "original_text": review["text"][:100] + "...",
            "drafted_response": REVIEW_RESPONSE_TEMPLATES[sentiment].format(reviewer=reviewer),
            "responded": review.get("responded", "false") == "true",
            "action_needed": review.get("responded", "false") == "false",
        }

    def run(self) -> dict:
        self.log("Running reputation management analysis...")

        reviews = self.load_csv("reviews.csv")
        patients = self.load_csv("patients.csv")

        # Build patient index for name lookup
        patient_index = {p["patient_id"]: p for p in patients}

        # Analyse existing reviews
        ratings = [parse_rating(r.get("rating", "3")) for r in reviews]
        current_avg = round(sum(ratings) / len(ratings), 2) if ratings else 0.0
        target_avg = 4.6

        unresponded = [r for r in reviews if r.get("responded", "false") == "false"]
        negative_reviews = [r for r in reviews if parse_rating(r.get("rating", "3")) <= 2]
        positive_reviews = [r for r in reviews if parse_rating(r.get("rating", "3")) >= 4]

        # Draft responses for unresponded reviews
        draft_responses = [self._draft_response(r) for r in unresponded[:5]]

        # Internal alerts for unhappy patients (before they post)
        # Flag active patients with NPS < 6 (at risk of posting negative review)
        internal_alerts = []
        for p in patients:
            nps = int(p.get("nps_score", 5))
            status = p.get("status", "")
            if nps <= 5 and "active" in status:
                internal_alerts.append({
                    "patient_id": p["patient_id"],
                    "name": p["name"],
                    "nps_score": nps,
                    "email": p["email"],
                    "phone": p["phone"],
                    "recommendation": "Contact personally before next appointment",
                    "risk": "high" if nps <= 3 else "medium",
                })

        # Review request targets — recent active patients with NPS >= 7
        review_request_targets = []
        for p in patients:
            nps = int(p.get("nps_score", 5))
            status = p.get("status", "active")
            if nps >= 7 and "active" in status:
                name = p["name"].split()[0]
                review_request_targets.append({
                    "patient_id": p["patient_id"],
                    "name": p["name"],
                    "phone": p["phone"],
                    "message": REVIEW_REQUEST_TEMPLATE.format(
                        name=name,
                        review_link=GOOGLE_REVIEW_LINK
                    ),
                })

        # Calculate reviews needed to reach target
        needed_5_star = 0
        if current_avg < target_avg and ratings:
            # How many 5-star reviews to reach 4.6?
            n = len(ratings)
            total = sum(ratings)
            target_total = target_avg * (n + needed_5_star)
            while (total + needed_5_star * 5) / (n + needed_5_star) < target_avg:
                needed_5_star += 1

        result = {
            "agent": self.name,
            "generated_at": self.timestamp,
            "summary": {
                "current_google_rating": current_avg,
                "target_rating": target_avg,
                "total_reviews": len(reviews),
                "unresponded_reviews": len(unresponded),
                "negative_reviews": len(negative_reviews),
                "positive_reviews": len(positive_reviews),
                "reviews_needed_to_reach_target": needed_5_star,
            },
            "review_responses": draft_responses,
            "review_request_targets": review_request_targets[:5],
            "internal_alerts": internal_alerts,
            "rating_recovery_plan": {
                "current": current_avg,
                "target": target_avg,
                "weeks_estimated": 6,
                "strategy": [
                    f"Request reviews from {len(review_request_targets)} happy patients this week",
                    f"Respond to {len(unresponded)} unresponded reviews",
                    f"Address {len(internal_alerts)} at-risk patients before they leave negative reviews",
                    "Add review request to post-visit SMS automation",
                ],
            },
            "insights": [
                f"Current rating: {current_avg}/5 — target: {target_avg}/5",
                f"Need ~{needed_5_star} more 5-star reviews to reach target",
                f"{len(unresponded)} reviews have received no response — bad for SEO & trust",
                f"{len(internal_alerts)} active patients at risk of negative review",
            ],
        }

        self.save_report("reputation_report.json", result)
        self.log(
            f"Rating: {current_avg}/5 → target {target_avg}/5. "
            f"{needed_5_star} 5-star reviews needed. "
            f"{len(unresponded)} responses to draft."
        )
        return result
