"""
Configuration for Smile Dublin Patient Retention AI System.
Replace placeholder values with real credentials when deploying.
"""

# Practice details
PRACTICE_NAME = "Smile Dublin"
PRACTICE_PHONE = "01-XXXXXXX"
PRACTICE_EMAIL = "hello@smiledublin.ie"
PRACTICE_WEBSITE = "https://smiledublin.ie"
PRACTICE_BOOKING_URL = "https://smiledublin.ie/book"
GOOGLE_REVIEW_LINK = "https://g.page/smiledublin/review"
GOOGLE_MAPS_LISTING = "https://maps.google.com/?cid=XXXX"

# Targets
GOOGLE_RATING_TARGET = 4.6
APPOINTMENT_UTILISATION_TARGET = 0.85  # 85%
RECALL_INTERVAL_MONTHS = 6
INACTIVE_THRESHOLD_MONTHS = 6

# SMS / Messaging (replace with real Twilio / WhatsApp API credentials)
TWILIO_ACCOUNT_SID = "YOUR_TWILIO_SID"
TWILIO_AUTH_TOKEN = "YOUR_TWILIO_TOKEN"
TWILIO_FROM_NUMBER = "+353XXXXXXXXX"

# Email (replace with real SendGrid / Mailchimp credentials)
SENDGRID_API_KEY = "YOUR_SENDGRID_KEY"
EMAIL_FROM = "hello@smiledublin.ie"
EMAIL_FROM_NAME = "Smile Dublin"

# Booking system
CALENDLY_LINK = "https://calendly.com/smiledublin"

# Automation (Zapier / Make webhooks — replace with real URLs)
ZAPIER_WEBHOOK_NEW_REVIEW = "https://hooks.zapier.com/hooks/catch/XXXX/XXXX/"
ZAPIER_WEBHOOK_CANCELLED_APPT = "https://hooks.zapier.com/hooks/catch/XXXX/XXXX/"

# LLM (optional — for AI-enhanced analysis)
# OpenAI-compatible endpoint (use free tier / local model)
LLM_API_URL = "https://api.openai.com/v1/chat/completions"
LLM_API_KEY = "YOUR_OPENAI_KEY"  # or use local LLM (Ollama, LM Studio)
LLM_MODEL = "gpt-3.5-turbo"  # cheapest option

# Data paths
DATA_DIR = "data"
REPORTS_DIR = "reports"

# Scheduler (set to True to enable automatic weekly runs)
SCHEDULER_ENABLED = False
SCHEDULER_DAY = "monday"
SCHEDULER_TIME = "08:00"
