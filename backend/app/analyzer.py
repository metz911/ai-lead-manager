import re

from app.gemini import ask_gemini, settings

URGENT = ["urgent", "asap", "next week", "this month", "every day"]
WEAK = ["just curious", "no plans", "free", "maybe", "later"]

def find(words, text):
    return [w for w in words if re.search(rf"\b{w}\b", text.lower())]

def rules(service, budget, message):
    score = 2 if budget >= 3000 else 1 if budget >= 800 else 0
    reasons = [f"Budget is €{budget:,.0f}"]
    urgent, weak = find(URGENT, message), find(WEAK, message)
    if urgent:
        score += 2
        reasons.append("urgency: " + ", ".join(urgent))
    if weak:
        score -= 2
        reasons.append("low interest: " + ", ".join(weak))
    category = "hot" if score >= 3 else "warm" if score >= 1 else "cold"
    return {"category": category, "summary": f"Enquiry about {service}",
            "reasoning": "; ".join(reasons), "source": "rule-based demo"}

def analyse(service, budget, message):
    try:
        if settings().get("DEMO_MODE", "true").lower() == "false":
            result = ask_gemini(service, budget, message)
            if result["category"] in ("hot", "warm", "cold"):
                return result
    except Exception as error:
        print("Gemini unavailable, using rules:", type(error).__name__)
    return rules(service, budget, message)