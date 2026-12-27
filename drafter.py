"""Intent + template support-reply drafter demo.

Self-made learning project. Messages are synthetic, drafts always need
human review before sending, and no API keys or external calls are used.
"""
from dataclasses import dataclass


@dataclass
class Draft:
    intent: str
    tone: str
    text: str
    needs_human_review: bool = True


INTENTS = {
    "refund": ("refund", "money back", "charged twice"),
    "login": ("login", "password", "sign in", "locked out"),
    "delivery": ("delivery", "shipping", "package", "arrive"),
    "cancel": ("cancel", "close my account", "unsubscribe"),
    "thanks": ("thank you", "thanks", "great service"),
}

TEMPLATES = {
    "refund": "Hello {name}, thank you for writing. I have noted your refund request and a team member will check the details before confirming next steps.",
    "login": "Hello {name}, sorry for the sign-in trouble. Please try the password reset link first; if it still fails, reply with the error message you see.",
    "delivery": "Hello {name}, thank you for asking about your delivery. We will check the latest status and update you once confirmed.",
    "cancel": "Hello {name}, I have noted your cancellation request. A team member will confirm the details with you before anything is closed.",
    "thanks": "Hello {name}, thank you for your kind message. We are glad the service helped.",
    "general": "Hello {name}, thank you for your message. A team member will review it and reply with the next step.",
}


def detect_intent(message):
    text = message.lower()
    best, hits = "general", 0
    for intent, keywords in INTENTS.items():
        found = sum(keyword in text for keyword in keywords)
        if found > hits:
            best, hits = intent, found
    return best


def detect_tone(message):
    text = message.lower()
    if any(word in text for word in ("angry", "unacceptable", "terrible", "urgent")):
        return "frustrated"
    if any(word in text for word in ("thank", "please", "great")):
        return "polite"
    return "neutral"


def draft_reply(message, customer_name="there"):
    intent = detect_intent(message)
    tone = detect_tone(message)
    text = TEMPLATES[intent].format(name=customer_name)
    if tone == "frustrated":
        text = "I understand this is frustrating, and I am sorry for the inconvenience. " + text
    return Draft(intent=intent, tone=tone, text=text)


SYNTHETIC_MESSAGES = [
    "Please refund me, I was charged twice.",
    "I am locked out and cannot sign in.",
    "Thank you, great service!",
]


if __name__ == "__main__":
    for message in SYNTHETIC_MESSAGES:
        print(message, "->", draft_reply(message))
