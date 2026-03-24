"""
Agent 1 — Feedback Intelligence Agent
Analyses Google Reviews, SMS replies, email feedback, and staff notes.
Performs sentiment analysis, clusters complaints into themes, and tracks trends.
Output: Weekly "Top Reasons Patients Leave" report.
"""

from collections import Counter, defaultdict
from .base_agent import BaseAgent


# Simple keyword-based sentiment & theme detection (no API key needed)
THEME_KEYWORDS = {
    "appointment_access": [
        "appointment", "wait", "available", "slot", "book", "weeks",
        "same-day", "next day", "busy", "full", "no slots"
    ],
    "slow_response": [
        "response", "reply", "slow", "days", "no follow", "follow-up",
        "unanswered", "nobody", "got back", "message", "waited"
    ],
    "outdated_digital": [
        "website", "online", "booking", "link", "page", "broken",
        "mobile", "outdated", "2010", "navigate", "phone", "contact"
    ],
    "pricing_transparency": [
        "price", "cost", "fee", "quote", "expensive", "list"
    ],
    "communication": [
        "reminder", "update", "message", "email", "sms", "notif"
    ],
}

POSITIVE_WORDS = {
    "brilliant", "great", "love", "excellent", "fantastic", "happy",
    "satisfied", "recommend", "professional", "helpful", "good", "best"
}
NEGATIVE_WORDS = {
    "poor", "bad", "awful", "terrible", "frustrated", "ridiculous",
    "never", "won't", "won't", "lost", "left", "gone", "worst", "broken"
}


def detect_theme(text: str) -> str:
    text_lower = text.lower()
    scores = {}
    for theme, keywords in THEME_KEYWORDS.items():
        scores[theme] = sum(1 for kw in keywords if kw in text_lower)
    best = max(scores, key=scores.get)
    return best if scores[best] > 0 else "other"


def detect_sentiment(text: str, rating: str = None) -> str:
    if rating:
        r = int(rating)
        if r >= 4:
            return "positive"
        elif r <= 2:
            return "negative"
        else:
            return "neutral"
    text_lower = text.lower()
    pos = sum(1 for w in POSITIVE_WORDS if w in text_lower)
    neg = sum(1 for w in NEGATIVE_WORDS if w in text_lower)
    if pos > neg:
        return "positive"
    elif neg > pos:
        return "negative"
    return "neutral"


class FeedbackAgent(BaseAgent):
    """Analyses all feedback sources and produces a themed weekly report."""

    def __init__(self):
        super().__init__("FeedbackAgent")

    def run(self) -> dict:
        self.log("Starting feedback analysis...")

        reviews = self.load_csv("reviews.csv")
        feedback = self.load_csv("feedback.csv")

        # — Analyse reviews
        theme_counts: Counter = Counter()
        sentiment_counts: Counter = Counter()
        theme_examples: defaultdict = defaultdict(list)

        for row in reviews:
            text = row.get("text", "")
            rating = row.get("rating", "")
            theme = detect_theme(text)
            sentiment = detect_sentiment(text, rating)
            theme_counts[theme] += 1
            sentiment_counts[sentiment] += 1
            theme_examples[theme].append({
                "source": "Google Review",
                "rating": rating,
                "excerpt": text[:120] + "..." if len(text) > 120 else text,
                "sentiment": sentiment,
            })

        # — Analyse staff/SMS/email feedback
        for row in feedback:
            text = row.get("message", "")
            theme = row.get("theme") or detect_theme(text)
            sentiment = row.get("sentiment") or detect_sentiment(text)
            theme_counts[theme] += 1
            sentiment_counts[sentiment] += 1
            theme_examples[theme].append({
                "source": row.get("channel", "unknown"),
                "excerpt": text[:120] + "..." if len(text) > 120 else text,
                "sentiment": sentiment,
            })

        total = sum(theme_counts.values()) or 1
        theme_breakdown = {
            theme: {
                "count": count,
                "percentage": round(count / total * 100, 1),
                "examples": theme_examples[theme][:2],
            }
            for theme, count in theme_counts.most_common()
        }

        avg_rating = sum(
            float(r.get("rating", 0)) for r in reviews if r.get("rating")
        ) / max(len(reviews), 1)

        top_issue = theme_counts.most_common(1)[0][0] if theme_counts else "unknown"
        top_pct = round(theme_counts[top_issue] / total * 100, 1)

        result = {
            "agent": self.name,
            "generated_at": self.timestamp,
            "summary": {
                "total_feedback_items": total,
                "average_google_rating": round(avg_rating, 2),
                "top_issue": top_issue,
                "top_issue_percentage": top_pct,
                "sentiment_breakdown": dict(sentiment_counts),
            },
            "theme_breakdown": theme_breakdown,
            "insight": (
                f"{top_pct}% of negative feedback relates to '{top_issue.replace('_', ' ')}'. "
                f"Average Google rating: {round(avg_rating, 2)}/5."
            ),
            "recommended_actions": [
                "Address appointment access as top priority",
                "Modernise online booking system",
                "Implement post-visit follow-up SMS",
                "Monitor competitor same-day booking advantage",
            ],
        }

        self.save_report("feedback_report.json", result)
        self.log(f"Insight → {result['insight']}")
        return result
