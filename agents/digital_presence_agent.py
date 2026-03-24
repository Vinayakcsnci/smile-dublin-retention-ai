"""
Agent 5 — Digital Presence Agent
Fixes outdated website, improves SEO, and generates weekly blog content.
Updates services, opening hours, FAQs, and online booking links.
"""

from datetime import datetime, timedelta
from .base_agent import BaseAgent


BLOG_TOPICS = [
    {
        "title": "How Often Should You Get a Dental Cleaning?",
        "slug": "how-often-dental-cleaning",
        "intro": (
            "Most people know they should visit the dentist regularly — "
            "but how often is often enough? The standard recommendation is "
            "every 6 months, though your dentist may suggest more frequent visits "
            "depending on your individual needs."
        ),
        "sections": [
            "Why 6-month check-ups matter",
            "Signs you might need more frequent cleanings",
            "What happens during a professional clean",
            "How to maintain good oral hygiene at home",
        ],
        "seo_keywords": ["dental cleaning Dublin", "teeth cleaning how often", "dentist Dublin"],
        "call_to_action": "Book your next cleaning at Smile Dublin today →",
    },
    {
        "title": "5 Signs You Might Need a Filling",
        "slug": "signs-you-need-a-filling",
        "intro": (
            "Cavities don't always hurt — at least not at first. "
            "Knowing the early warning signs can save you from more "
            "costly treatment later on."
        ),
        "sections": [
            "Tooth sensitivity to hot or cold",
            "Visible holes or dark spots",
            "Pain when biting or chewing",
            "Food getting stuck in the same spot",
            "When to call your dentist",
        ],
        "seo_keywords": ["dental filling Dublin", "cavity symptoms", "dentist Dublin"],
        "call_to_action": "Concerned about a tooth? Book a same-day consultation →",
    },
    {
        "title": "Teeth Whitening: What You Need to Know",
        "slug": "teeth-whitening-guide",
        "intro": (
            "Professional teeth whitening is one of the most popular cosmetic "
            "dental treatments. But is it right for everyone? "
            "Here's what to expect."
        ),
        "sections": [
            "Professional vs over-the-counter whitening",
            "How long results last",
            "Who is a good candidate",
            "Aftercare tips",
        ],
        "seo_keywords": ["teeth whitening Dublin", "professional whitening", "smile Dublin"],
        "call_to_action": "Ask about our whitening options at Smile Dublin →",
    },
]

SERVICES_LIST = [
    {"name": "General Check-Up & Clean", "price_range": "€60–€80", "duration": "45 mins"},
    {"name": "Teeth Whitening", "price_range": "€250–€350", "duration": "60 mins"},
    {"name": "Fillings (Composite)", "price_range": "€80–€150", "duration": "45 mins"},
    {"name": "Root Canal", "price_range": "€350–€600", "duration": "90 mins"},
    {"name": "Orthodontics / Braces", "price_range": "€2,000–€5,000", "duration": "Ongoing"},
    {"name": "Crowns", "price_range": "€500–€900", "duration": "2 visits"},
    {"name": "Bridges", "price_range": "€600–€1,200", "duration": "2 visits"},
    {"name": "Emergency Appointment", "price_range": "€80–€120", "duration": "30 mins"},
]

FAQS = [
    {
        "q": "How do I book an appointment?",
        "a": "You can book online at smiledublin.ie/book, call us at 01-XXXXXXX, or reply to any SMS reminder.",
    },
    {
        "q": "Do you offer same-day appointments?",
        "a": "Yes! We keep daily same-day slots available for urgent cases. Call us first thing in the morning.",
    },
    {
        "q": "What insurance do you accept?",
        "a": "We accept VHI, Laya Healthcare, Irish Life, and most major dental plans. We also offer payment plans.",
    },
    {
        "q": "How do I know when I'm due for a check-up?",
        "a": "We'll send you an SMS reminder when you're due. You can also book directly online any time.",
    },
    {
        "q": "What are your opening hours?",
        "a": "Mon–Fri: 8am–6pm. Saturday: 9am–2pm. Emergency slots available on request.",
    },
]


class DigitalPresenceAgent(BaseAgent):
    """Generates website content updates, blog posts, and SEO improvements."""

    def __init__(self):
        super().__init__("DigitalPresenceAgent")

    def _generate_this_weeks_blog(self) -> dict:
        # Rotate through topics based on week number
        week_num = datetime.now().isocalendar()[1]
        topic = BLOG_TOPICS[week_num % len(BLOG_TOPICS)]
        today = datetime.now().strftime("%Y-%m-%d")
        return {
            **topic,
            "publish_date": today,
            "estimated_read_time": "3 minutes",
            "word_count_target": 600,
        }

    def run(self) -> dict:
        self.log("Generating digital presence updates...")

        blog_post = self._generate_this_weeks_blog()

        # SEO audit (simulated)
        seo_issues = [
            {"issue": "No booking CTA on homepage", "priority": "high", "fix": "Add 'Book Now' button above the fold"},
            {"issue": "Page load speed > 4 seconds on mobile", "priority": "high", "fix": "Compress images, enable caching"},
            {"issue": "Missing meta descriptions on 3 pages", "priority": "medium", "fix": "Add keyword-rich meta descriptions"},
            {"issue": "No Google Business profile posts in 3 months", "priority": "medium", "fix": "Post weekly update with booking link"},
            {"issue": "Booking page not mobile-friendly", "priority": "high", "fix": "Rebuild booking form for mobile"},
        ]

        website_updates = {
            "homepage": {
                "needed": [
                    "Add 'Book Online' button (primary CTA)",
                    "Update hero image — current one looks dated",
                    "Add Google Reviews widget (current rating badge)",
                    "List same-day appointment availability",
                ],
            },
            "services_page": {
                "services": SERVICES_LIST,
                "note": "Price ranges added for transparency — reduces pre-call friction",
            },
            "faqs_page": {
                "faqs": FAQS,
            },
            "opening_hours": {
                "monday_friday": "8:00am – 6:00pm",
                "saturday": "9:00am – 2:00pm",
                "sunday": "Closed",
                "emergency": "Call 01-XXXXXXX for out-of-hours emergencies",
            },
        }

        google_business_post = {
            "text": (
                "🦷 Same-day dental appointments now available at Smile Dublin! "
                "No long waits — book online in under 60 seconds. "
                "New patients welcome. Call 01-XXXXXXX or visit smiledublin.ie/book"
            ),
            "cta": "Book online",
            "link": "https://smiledublin.ie/book",
            "recommended_frequency": "Weekly",
        }

        result = {
            "agent": self.name,
            "generated_at": self.timestamp,
            "blog_post_this_week": blog_post,
            "seo_issues": seo_issues,
            "website_updates": website_updates,
            "google_business_post": google_business_post,
            "booking_tool_recommendation": {
                "tool": "Calendly (free tier)",
                "link": "calendly.com",
                "embed": "Embed on website + link in Google Maps, SMS, email signatures",
                "backup": "Google Forms as fallback if Calendly unavailable",
            },
            "insights": [
                f"{len([s for s in seo_issues if s['priority'] == 'high'])} high-priority SEO issues need immediate attention",
                "No online booking = losing patients to competitors daily",
                "Weekly blog posts improve local SEO within 4–8 weeks",
                "Google Business profile posts increase click-through from Maps",
            ],
        }

        self.save_report("digital_presence_report.json", result)
        self.log(
            f"Generated blog post: '{blog_post['title']}'. "
            f"{len(seo_issues)} SEO issues identified. "
            f"{len([s for s in seo_issues if s['priority'] == 'high'])} high priority."
        )
        return result
